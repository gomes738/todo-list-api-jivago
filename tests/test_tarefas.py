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


# ============================================================
# 4. Testes de filtros e consultas (GET /tarefas?...)
# ============================================================


def test_filtrar_tarefas_concluidas(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?concluida=true")

    assert response.status_code == 200
    tarefas = response.json()["tarefas"]
    assert len(tarefas) == 2
    assert all(t["concluida"] is True for t in tarefas)


def test_filtrar_tarefas_pendentes(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?concluida=false")

    assert response.status_code == 200
    tarefas = response.json()["tarefas"]
    assert len(tarefas) == 2
    assert all(t["concluida"] is False for t in tarefas)


def test_filtrar_tarefas_por_situacao_sem_resultados(client: TestClient, tarefa_criada: dict):
    response = client.get("/tarefas?concluida=true")

    assert response.status_code == 200
    dados = response.json()
    assert dados["total"] == 0
    assert dados["tarefas"] == []


def test_filtrar_tarefas_por_tag(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?tag=python")

    assert response.status_code == 200
    tarefas = response.json()["tarefas"]
    assert len(tarefas) == 3
    assert all("python" in [tag.lower() for tag in t["tags"]] for t in tarefas)


def test_filtrar_tarefas_por_tag_sem_resultados(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?tag=inexistente")

    assert response.status_code == 200
    dados = response.json()
    assert dados["total"] == 0
    assert dados["tarefas"] == []


def test_filtrar_tarefas_por_titulo(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?titulo=python")

    assert response.status_code == 200
    tarefas = response.json()["tarefas"]
    assert len(tarefas) == 2
    assert all("python" in t["titulo"].lower() for t in tarefas)


def test_filtrar_tarefas_por_titulo_sem_resultados(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?titulo=nao_existe_123")

    assert response.status_code == 200
    dados = response.json()
    assert dados["total"] == 0
    assert dados["tarefas"] == []


# ============================================================
# 4.1. Testes de combinação de filtros
# ============================================================


def test_combinar_filtros_concluida_e_tag(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?concluida=false&tag=python")

    assert response.status_code == 200
    tarefas = response.json()["tarefas"]
    assert len(tarefas) == 1
    assert all(
        t["concluida"] is False and "python" in [tag.lower() for tag in t["tags"]]
        for t in tarefas
    )


def test_combinar_filtros_com_ordenacao(client: TestClient, tarefas_exemplo: list[dict]):
    # Inclui mais uma tarefa pendente com tag python para validar ordenação
    client.post(
        "/tarefas",
        json={"titulo": "Nova tarefa Python", "descricao": "Recente", "tags": ["python"]},
    )

    response = client.get(
        "/tarefas?concluida=false&tag=python&ordenar_por=data_criacao&ordem=desc"
    )

    assert response.status_code == 200
    tarefas = response.json()["tarefas"]
    assert len(tarefas) == 2
    assert all(
        t["concluida"] is False and "python" in [tag.lower() for tag in t["tags"]]
        for t in tarefas
    )
    datas = [t["data_criacao"] for t in tarefas]
    assert datas == sorted(datas, reverse=True)


# ============================================================
# 5. Testes de ordenação
# ============================================================


def test_ordenar_tarefas_por_data_criacao_asc(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?ordenar_por=data_criacao&ordem=asc")

    assert response.status_code == 200
    datas = [t["data_criacao"] for t in response.json()["tarefas"]]
    assert datas == sorted(datas)


def test_ordenar_tarefas_por_data_criacao_desc(client: TestClient, tarefas_exemplo: list[dict]):
    response = client.get("/tarefas?ordenar_por=data_criacao&ordem=desc")

    assert response.status_code == 200
    datas = [t["data_criacao"] for t in response.json()["tarefas"]]
    assert datas == sorted(datas, reverse=True)


def test_ordenar_tarefas_por_data_atualizacao_asc_e_desc(
    client: TestClient, tarefas_exemplo: list[dict]
):
    resp_asc = client.get("/tarefas?ordenar_por=data_atualizacao&ordem=asc")
    resp_desc = client.get("/tarefas?ordenar_por=data_atualizacao&ordem=desc")

    assert resp_asc.status_code == 200
    assert resp_desc.status_code == 200
    datas_asc = [t["data_atualizacao"] for t in resp_asc.json()["tarefas"]]
    datas_desc = [t["data_atualizacao"] for t in resp_desc.json()["tarefas"]]
    assert datas_asc == sorted(datas_asc)
    assert datas_desc == sorted(datas_desc, reverse=True)


def test_ordenar_tarefas_por_titulo_asc_e_desc(client: TestClient, tarefas_exemplo: list[dict]):
    resp_asc = client.get("/tarefas?ordenar_por=titulo&ordem=asc")
    resp_desc = client.get("/tarefas?ordenar_por=titulo&ordem=desc")

    assert resp_asc.status_code == 200
    assert resp_desc.status_code == 200
    titulos_asc = [t["titulo"] for t in resp_asc.json()["tarefas"]]
    titulos_desc = [t["titulo"] for t in resp_desc.json()["tarefas"]]
    assert titulos_asc == sorted(titulos_asc, key=str.lower)
    assert titulos_desc == sorted(titulos_desc, key=str.lower, reverse=True)


def test_ordenar_tarefas_por_id_asc_e_desc(client: TestClient, tarefas_exemplo: list[dict]):
    resp_asc = client.get("/tarefas?ordenar_por=id&ordem=asc")
    resp_desc = client.get("/tarefas?ordenar_por=id&ordem=desc")

    assert resp_asc.status_code == 200
    assert resp_desc.status_code == 200
    ids_asc = [t["id"] for t in resp_asc.json()["tarefas"]]
    ids_desc = [t["id"] for t in resp_desc.json()["tarefas"]]
    assert ids_asc == sorted(ids_asc)
    assert ids_desc == sorted(ids_desc, reverse=True)


# ============================================================
# 6. Testes de validação e tratamento de erros
# ============================================================


def test_erro_tipo_invalido_campo_concluida_no_put(client: TestClient, tarefa_criada: dict):
    tarefa_id = tarefa_criada["id"]
    response = client.put(
        f"/tarefas/{tarefa_id}",
        json={
            "titulo": "Título válido",
            "descricao": "Descrição válida",
            "concluida": "nao_e_booleano",
            "tags": ["python"],
        },
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_erro_tipo_invalido_query_concluida(client: TestClient):
    response = client.get("/tarefas?concluida=texto_invalido")

    assert response.status_code == 422
    assert "detail" in response.json()


def test_erro_parametro_ordenar_por_invalido(client: TestClient):
    response = client.get("/tarefas?ordenar_por=campo_inexistente")

    assert response.status_code == 422
    assert "detail" in response.json()


def test_erro_parametro_ordem_invalido(client: TestClient):
    response = client.get("/tarefas?ordenar_por=id&ordem=aleatoria")

    assert response.status_code == 422
    assert "detail" in response.json()


def test_mensagem_erro_404_para_id_inexistente(client: TestClient):
    get_resp = client.get("/tarefas/9999")
    put_resp = client.put(
        "/tarefas/9999",
        json={"titulo": "x", "descricao": "y", "concluida": False, "tags": []},
    )
    del_resp = client.delete("/tarefas/9999")

    for resp in (get_resp, put_resp, del_resp):
        assert resp.status_code == 404
        assert resp.json()["detail"] == "Tarefa não encontrada"
