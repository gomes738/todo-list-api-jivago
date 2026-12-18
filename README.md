# 📋 To-Do List API & Testes Automatizados

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.168+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-9.2+-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)

**Programação para Internet II**  
API REST de Gerenciamento de Tarefas (To-Do List) e Suíte de Testes Automatizados

</div>

---

## 👤 Autor

- **Antonio Carlos Gomes**

---

## 📌 Sobre o Projeto

Este repositório reúne duas atividades práticas desenvolvidas para a disciplina de **Programação para Internet II**:

1. **Atividade 1 — Desenvolvimento da API REST (To-Do List)** com **FastAPI**.
2. **Atividade 2 — Testes Automatizados** da API com **Pytest** e **TestClient**.

---

## 🧩 Atividade 1 — API de Lista de Tarefas (To-Do)

Desenvolvimento de uma **API REST** para gerenciamento de tarefas em memória, aplicando conceitos de métodos HTTP (`GET`, `POST`, `PUT`, `DELETE`), parâmetros de rota, *Query Parameters*, validação com Pydantic, paginação, filtragem e ordenação.

### Modelo de Dados

```json
{
    "id": 1,
    "titulo": "Estudar FastAPI",
    "descricao": "Revisar criação de APIs REST",
    "concluida": false,
    "tags": ["python", "fastapi", "backend"],
    "data_criacao": "2026-09-09T08:30:00",
    "data_atualizacao": "2026-09-09T08:30:00"
}
```

- `id`, `concluida` (`false` inicial), `data_criacao` e `data_atualizacao` são gerenciados automaticamente pela aplicação.
- Em atualizações (`PUT`), `data_atualizacao` é atualizada automaticamente mantendo `data_criacao` intacta.

### Endpoints Implementados

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/tarefas` | Cria uma nova tarefa (`201 Created`) |
| `GET` | `/tarefas` | Lista tarefas com suporte a filtros, ordenação, período e paginação |
| `GET` | `/tarefas/{id}` | Consulta uma tarefa específica pelo `id` (`404` se não existir) |
| `PUT` | `/tarefas/{id}` | Atualiza os dados de uma tarefa (`404` se não existir) |
| `DELETE` | `/tarefas/{id}` | Remove uma tarefa pelo `id` (`404` se não existir) |

### Query Parameters em `GET /tarefas`

- **Filtros:** `concluida` (`true`/`false`), `tag` (ex.: `?tag=python`), `titulo` (busca parcial, ex.: `?titulo=python`), `data_inicio` e `data_fim` (`YYYY-MM-DD`).
- **Ordenação:** `ordenar_por` (`id`, `titulo`, `data_criacao`, `data_atualizacao`) e `ordem` (`asc` ou `desc`).
- **Paginação:** `pagina` (padrão `1`) e `limite` (padrão `10`, máximo `100`), retornando `{ "pagina", "limite", "total", "tarefas" }`.
- **Combinação:** Todos os filtros, ordenação e paginação podem ser combinados na mesma requisição.

---

## 🧪 Atividade 2 — Testes Automatizados com Pytest

Suíte de testes automatizados usando **Pytest** e `TestClient` do FastAPI (com `httpx2`, `anyio` e `starlette`), executada diretamente sobre a aplicação sem necessidade de subir um servidor externo.

### Organização dos Testes

- **`tests/conftest.py`**:
  - `limpar_banco` (`autouse=True`): limpa o banco em memória antes e depois de cada teste para garantir isolamento.
  - `client`: fornece a instância do `TestClient(app)`.
  - `tarefa_criada` e `tarefas_exemplo`: fixtures reutilizáveis para cenários de CRUD, filtros e ordenação.
- **`tests/test_tarefas.py`** (**33 testes**):
  - **Criação (`POST /tarefas`)**: criação com dados válidos (`201`), preenchimento automático de `id`, `concluida=false` e datas, múltiplas tags e rejeição sem `titulo` (`422`).
  - **Consulta (`GET /tarefas` e `GET /tarefas/{id}`)**: lista vazia, listagem completa com validação de campos e quantidade, consulta por `id` e erro `404`.
  - **Atualização (`PUT /tarefas/{id}`)**: atualização de título/descrição, conclusão, tags, atualização de `data_atualizacao` preservando `data_criacao` e erro `404`.
  - **Exclusão (`DELETE /tarefas/{id}`)**: exclusão de tarefa existente, remoção da listagem, `404` na consulta posterior e `404` para `id` inexistente.
  - **Filtros e combinações**: `concluida`, `tag`, `titulo` (com resultados e sem resultados), combinação de filtros e combinação com ordenação.
  - **Ordenação**: `asc` e `desc` por `data_criacao`, `data_atualizacao`, `titulo` e `id`.
  - **Validação e erros**: tipos inválidos no campo `concluida`, parâmetros inválidos em `ordenar_por`/`ordem` (`422`) e mensagens de erro `404`.

---

## 📁 Estrutura do Projeto

```text
todo-list-api-jivago/
├── main.py                # Rotas e regras da API FastAPI
├── schemas.py             # Schemas Pydantic de entrada e saída
├── tests/
│   ├── __init__.py
│   ├── conftest.py        # Fixtures do Pytest (TestClient e dados)
│   └── test_tarefas.py    # 33 testes automatizados
├── pyproject.toml         # Configuração e dependências do projeto
├── uv.lock                # Lockfile das dependências
└── README.md              # Documentação do projeto
```

---

## ⚙️ Como Rodar o Projeto

### Pré-requisitos

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recomendado) ou `pip`

### 1. Clonar o repositório e instalar dependências

```bash
git clone https://github.com/gomes738/todo-list-api-jivago.git
cd todo-list-api-jivago
uv sync
```

### 2. Executar a API

```bash
uv run uvicorn main:app --reload
```

A API ficará disponível em **http://127.0.0.1:8000**:
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

### 3. Executar os Testes Automatizados

```bash
uv run pytest -v
```

<details>
<summary>Alternativa usando venv + pip (sem uv)</summary>

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install "fastapi[standard]" pytest httpx2
uvicorn main:app --reload
pytest -v
```

</details>
