import sys
from datetime import datetime, timedelta
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from main import app, banco  # noqa: E402


@pytest.fixture(autouse=True)
def limpar_banco():
    """Garante que o banco em memória comece vazio em cada teste."""
    banco.clear()
    yield
    banco.clear()


@pytest.fixture
def client() -> TestClient:
    """Retorna uma instância do TestClient para a aplicação FastAPI."""
    return TestClient(app)


@pytest.fixture
def tarefa_criada(client: TestClient) -> dict:
    """Cria e retorna uma tarefa de exemplo via endpoint POST /tarefas."""
    payload = {
        "titulo": "Estudar FastAPI",
        "descricao": "Revisar criação de APIs REST",
        "tags": ["python", "fastapi", "backend"],
    }
    response = client.post("/tarefas", json=payload)
    assert response.status_code == 201
    return response.json()["tarefa"]


@pytest.fixture
def tarefas_exemplo() -> list[dict]:
    """Popula o banco com tarefas variadas para testes de filtro e ordenação."""
    base = datetime(2026, 9, 10, 10, 0, 0)
    itens = [
        {
            "id": 1,
            "titulo": "Estudar Python",
            "descricao": "Revisar funções e classes",
            "concluida": False,
            "tags": ["python", "estudos"],
            "data_criacao": base - timedelta(days=3),
            "data_atualizacao": base - timedelta(days=1),
        },
        {
            "id": 2,
            "titulo": "API com FastAPI",
            "descricao": "Implementar endpoints REST",
            "concluida": True,
            "tags": ["python", "fastapi"],
            "data_criacao": base - timedelta(days=2),
            "data_atualizacao": base,
        },
        {
            "id": 3,
            "titulo": "Comprar café",
            "descricao": "Passar no mercado",
            "concluida": False,
            "tags": ["casa"],
            "data_criacao": base - timedelta(days=1),
            "data_atualizacao": base - timedelta(days=2),
        },
        {
            "id": 4,
            "titulo": "Exercícios de Python",
            "descricao": "Praticar listas e dicionários",
            "concluida": True,
            "tags": ["python", "pratica"],
            "data_criacao": base,
            "data_atualizacao": base - timedelta(hours=12),
        },
    ]
    banco.extend(itens)
    return itens
