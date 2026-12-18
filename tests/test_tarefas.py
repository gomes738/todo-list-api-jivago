from datetime import datetime
from fastapi.testclient import TestClient


CAMPOS_OBRIGATORIOS = {
    "id",
    "titulo",
    "descricao",
    "concluida",
    "tags",
    "data_criacao",
    "data_atualizacao",
}


# ============================================================
# 3.1. Testes de criação de tarefas (POST /tarefas)
# ============================================================


def test_criar_tarefa_com_dados_validos(client: TestClient):
    payload = {
        "titulo": "Estudar Python",
        "descricao": "Revisar funções e classes",
        "tags": ["python", "estudos"],
    }
    response = client.post("/tarefas", json=payload)

    assert response.status_code == 201
    tarefa = response.json()["tarefa"]

    assert CAMPOS_OBRIGATORIOS.issubset(tarefa.keys())
    assert isinstance(tarefa["id"], int) and tarefa["id"] >= 1
    assert tarefa["titulo"] == payload["titulo"]
    assert tarefa["descricao"] == payload["descricao"]
    assert tarefa["concluida"] is False
    assert tarefa["tags"] == payload["tags"]
    assert datetime.fromisoformat(tarefa["data_criacao"])
    assert datetime.fromisoformat(tarefa["data_atualizacao"])


def test_criar_tarefa_com_varias_tags(client: TestClient):
    tags = ["python", "fastapi", "backend", "api", "rest"]
    response = client.post(
        "/tarefas",
        json={
            "titulo": "Configurar API",
            "descricao": "Definir rotas e schemas",
            "tags": tags,
        },
    )

    assert response.status_code == 201
    assert response.json()["tarefa"]["tags"] == tags


def test_criar_tarefa_sem_titulo_retorna_erro(client: TestClient):
    response = client.post(
        "/tarefas",
        json={"descricao": "Sem título", "tags": ["teste"]},
    )

    assert response.status_code == 422


# ============================================================
# 3.2. Testes de consulta de tarefas (GET /tarefas e GET /tarefas/{id})
# ============================================================


def test_listar_tarefas_lista_vazia(client: TestClient):
    response = client.get("/tarefas")

    assert response.status_code == 200
    dados = response.json()
    assert dados["total"] == 0
    assert dados["tarefas"] == []


def test_listar_todas_as_tarefas(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas")

    assert response.status_code == 200
    dados = response.json()
    assert dados["total"] == len(tarefas_exemplo)
    assert len(dados["tarefas"]) == len(tarefas_exemplo)
    for tarefa in dados["tarefas"]:
        assert CAMPOS_OBRIGATORIOS.issubset(tarefa.keys())


def test_consultar_tarefa_existente(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    response = client.get(f"/tarefas/{tarefa_id}")

    assert response.status_code == 200
    dados = response.json()
    assert dados["id"] == tarefa_id
    assert dados["titulo"] == tarefa_criada["titulo"]
    assert dados["descricao"] == tarefa_criada["descricao"]
    assert dados["tags"] == tarefa_criada["tags"]


def test_consultar_tarefa_inexistente(client: TestClient):
    response = client.get("/tarefas/9999")

    assert response.status_code == 404


# ============================================================
# 3.3. Testes de atualização de tarefas (PUT /tarefas/{id})
# ============================================================


def test_atualizar_titulo_e_descricao(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    response = client.put(
        f"/tarefas/{tarefa_id}",
        json={
            "titulo": "Título atualizado",
            "descricao": "Descrição atualizada",
            "concluida": False,
            "tags": tarefa_criada["tags"],
        },
    )

    assert response.status_code == 200
    atualizada = response.json()["tarefa"]
    assert atualizada["titulo"] == "Título atualizado"
    assert atualizada["descricao"] == "Descrição atualizada"


def test_atualizar_estado_para_concluida(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    response = client.put(
        f"/tarefas/{tarefa_id}",
        json={
            "titulo": tarefa_criada["titulo"],
            "descricao": tarefa_criada["descricao"],
            "concluida": True,
            "tags": tarefa_criada["tags"],
        },
    )

    assert response.status_code == 200
    assert response.json()["tarefa"]["concluida"] is True


def test_atualizar_tags_da_tarefa(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    novas_tags = ["pytest", "qualidade"]
    response = client.put(
        f"/tarefas/{tarefa_id}",
        json={
            "titulo": tarefa_criada["titulo"],
            "descricao": tarefa_criada["descricao"],
            "concluida": tarefa_criada["concluida"],
            "tags": novas_tags,
        },
    )

    assert response.status_code == 200
    assert response.json()["tarefa"]["tags"] == novas_tags


def test_atualizar_data_atualizacao(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    response = client.put(
        f"/tarefas/{tarefa_id}",
        json={
            "titulo": "Novo título",
            "descricao": "Nova descrição",
            "concluida": True,
            "tags": ["atualizada"],
        },
    )

    assert response.status_code == 200
    atualizada = response.json()["tarefa"]
    assert atualizada["data_criacao"] == tarefa_criada["data_criacao"]
    assert datetime.fromisoformat(atualizada["data_atualizacao"]) >= datetime.fromisoformat(
        tarefa_criada["data_atualizacao"]
    )
    assert atualizada["data_atualizacao"] != tarefa_criada["data_atualizacao"]


def test_atualizar_tarefa_inexistente(client: TestClient):
    response = client.put(
        "/tarefas/9999",
        json={
            "titulo": "Inexistente",
            "descricao": "Não existe",
            "concluida": False,
            "tags": [],
        },
    )

    assert response.status_code == 404


# ============================================================
# 3.4. Testes de exclusão de tarefas (DELETE /tarefas/{id})
# ============================================================


def test_excluir_tarefa_existente(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]

    delete_resp = client.delete(f"/tarefas/{tarefa_id}")
    assert delete_resp.status_code in (200, 204)

    lista_resp = client.get("/tarefas")
    assert lista_resp.status_code == 200
    ids = [t["id"] for t in lista_resp.json()["tarefas"]]
    assert tarefa_id not in ids

    get_resp = client.get(f"/tarefas/{tarefa_id}")
    assert get_resp.status_code == 404


def test_excluir_tarefa_inexistente(client: TestClient):
    response = client.delete("/tarefas/9999")

    assert response.status_code == 404
