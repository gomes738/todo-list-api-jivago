

from datetime import datetime, date
from typing import Optional

from fastapi import FastAPI, HTTPException, Query

from schemas import (
    TarefaSchema,
    TarefaAtualizacao,
    TarefaBD,
    TarefasPublic,
    ListaTarefasPublic
)


app = FastAPI(
    title="API de Lista de Tarefas",
    description="API REST para gerenciamento de tarefas",
    version="1.0.0"
)


# Banco de dados em memória
banco: list[dict] = [
    {
        "id": 1,
        "titulo": "Estudar",
        "descricao": "Revisar conteúdos de Prog. Para Web",
        "concluida": False,
        "tags": ["python", "estudos"],
        "data_criacao": datetime.now(),
        "data_atualizacao": datetime.now()
    },
    {
        "id": 2,
        "titulo": "Ler um livro",
        "descricao": "Ler ao menos 10 páginas por dia",
        "concluida": False,
        "tags": ["estudos", "leitura"],
        "data_criacao": datetime.now(),
        "data_atualizacao": datetime.now()
    }
]


# ============================================================
# POST - Criar tarefa
# ============================================================

@app.post("/tarefas", response_model=TarefasPublic, status_code=201)
def criar_tarefa(tarefa: TarefaSchema):

    novo_id = max(
        [t["id"] for t in banco],
        default=0
    ) + 1

    agora = datetime.now()

    nova_tarefa = {
        "id": novo_id,
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "concluida": False,
        "tags": tarefa.tags,
        "data_criacao": agora,
        "data_atualizacao": agora
    }

    banco.append(nova_tarefa)

    return {
        "mensagem": "Tarefa criada com sucesso!",
        "tarefa": nova_tarefa
    }


# ============================================================
# GET - Listar tarefas
# ============================================================

@app.get("/tarefas", response_model=ListaTarefasPublic)
def listar_tarefas(
    concluida: Optional[bool] = None,
    tag: Optional[str] = None,
    titulo: Optional[str] = None,

    ordenar_por: Optional[str] = Query(
        None,
        pattern="^(id|titulo|data_criacao|data_atualizacao)$"
    ),

    ordem: Optional[str] = Query(
        "asc",
        pattern="^(asc|desc)$"
    ),

    pagina: int = Query(1, ge=1),
    limite: int = Query(10, ge=1, le=100),

    data_inicio: Optional[date] = None,
    data_fim: Optional[date] = None
):

    tarefas = banco.copy()

    # --------------------------------------------------------
    # Filtro por situação
    # --------------------------------------------------------

    if concluida is not None:
        tarefas = [
            tarefa
            for tarefa in tarefas
            if tarefa["concluida"] == concluida
        ]

    # --------------------------------------------------------
    # Filtro por tag
    # --------------------------------------------------------

    if tag:
        tarefas = [
            tarefa
            for tarefa in tarefas
            if tag.lower() in [
                t.lower() for t in tarefa["tags"]
            ]
        ]

    # --------------------------------------------------------
    # Filtro por título
    # --------------------------------------------------------

    if titulo:
        tarefas = [
            tarefa
            for tarefa in tarefas
            if titulo.lower() in tarefa["titulo"].lower()
        ]

    # --------------------------------------------------------
    # Filtro por período
    # --------------------------------------------------------

    if data_inicio:
        tarefas = [
            tarefa
            for tarefa in tarefas
            if tarefa["data_criacao"].date() >= data_inicio
        ]

    if data_fim:
        tarefas = [
            tarefa
            for tarefa in tarefas
            if tarefa["data_criacao"].date() <= data_fim
        ]

    # --------------------------------------------------------
    # Ordenação
    # --------------------------------------------------------

    if ordenar_por:

        tarefas.sort(
            key=lambda tarefa: (
                tarefa[ordenar_por].lower()
                if ordenar_por == "titulo"
                else tarefa[ordenar_por]
            ),
            reverse=(ordem == "desc")
        )

    # --------------------------------------------------------
    # Paginação
    # --------------------------------------------------------

    total = len(tarefas)

    inicio = (pagina - 1) * limite
    fim = inicio + limite

    tarefas_paginadas = tarefas[inicio:fim]

    return {
        "pagina": pagina,
        "limite": limite,
        "total": total,
        "tarefas": tarefas_paginadas
    }


# ============================================================
# GET - Consultar tarefa por ID
# ============================================================

@app.get("/tarefas/{id}", response_model=TarefaBD)
def buscar_tarefa(id: int):

    for tarefa in banco:

        if tarefa["id"] == id:
            return tarefa

    raise HTTPException(
        status_code=404,
        detail="Tarefa não encontrada"
    )


# ============================================================
# PUT - Atualizar tarefa
# ============================================================

@app.put("/tarefas/{id}", response_model=TarefasPublic)
def atualizar_tarefa(
    id: int,
    dados: TarefaAtualizacao
):


    for tarefa in banco:

        if tarefa["id"] == id:

            tarefa["titulo"] = dados.titulo
            tarefa["descricao"] = dados.descricao
            tarefa["concluida"] = dados.concluida
            tarefa["tags"] = dados.tags

            tarefa["data_atualizacao"] = datetime.now()

            return {
                "mensagem": "Tarefa atualizada com sucesso!",
                "tarefa": tarefa
            }

    raise HTTPException(
        status_code=404,
        detail="Tarefa não encontrada"
    )


# ============================================================
# DELETE - Excluir tarefa
# ============================================================

@app.delete("/tarefas/{id}")
def excluir_tarefa(id: int):

    for indice, tarefa in enumerate(banco):

        if tarefa["id"] == id:

            banco.pop(indice)

            return {
                "mensagem": "Tarefa excluída com sucesso!"
            }

    raise HTTPException(
        status_code=404,
        detail="Tarefa não encontrada"
    )