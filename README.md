# 📋 To-Do List API

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![License](https://img.shields.io/badge/Licença-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)

**Atividade Prática — Programação para Internet II**  
Desenvolvimento de uma API REST de Gerenciamento de Tarefas

</div>

---

## 👥 Integrantes

| Nome | Participação |
|------|-------------|
| 🎓 Antonio Carlos Gomes | Desenvolvimento em conjunto via AnyDesk |
| 🎓 Maria Clara Almeida Martins | Desenvolvimento em conjunto via AnyDesk |
| 🎓 Douglas Leone Cunha Pinheiro | Desenvolvimento em conjunto via AnyDesk |

> **Nota:** O projeto foi desenvolvido de forma colaborativa e simultânea pelos três integrantes utilizando a ferramenta **AnyDesk**, que permite acesso remoto compartilhado à máquina de desenvolvimento, garantindo a participação ativa de todos durante a codificação.

---

## 📚 Contexto Acadêmico

| Campo | Informação |
|-------|-----------|
| **Disciplina** | Programação para Internet II |
| **Atividade** | Atividade Prática — Desenvolvimento de API |
| **Modalidade** | Trio |
| **Metodologia** | Programação colaborativa (AnyDesk) |

---

## 🎯 Objetivo

Desenvolver uma **API REST** para gerenciamento de uma lista de tarefas (*To-Do List*), aplicando os conceitos estudados em aula sobre:

- Desenvolvimento de APIs com **FastAPI**
- Métodos HTTP (`GET`, `POST`, `PUT`, `DELETE`)
- **Parâmetros de rota** e **Query Parameters**
- Manipulação e organização de dados
- Paginação, filtragem e ordenação de resultados

A API permite **criar, consultar, atualizar e excluir** tarefas, além de pesquisa avançada com filtros combinados e ordenação.

---

## 🗂️ Modelo de Dados

Cada tarefa é representada pelo seguinte modelo:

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

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | `int` | Identificador único, gerado automaticamente |
| `titulo` | `string` | Título da tarefa |
| `descricao` | `string` | Descrição detalhada da tarefa |
| `concluida` | `boolean` | Status de conclusão (`true` / `false`) |
| `tags` | `list[string]` | Etiquetas associadas à tarefa |
| `data_criacao` | `datetime` | Data/hora de criação — preenchida automaticamente |
| `data_atualizacao` | `datetime` | Data/hora da última atualização — atualizada automaticamente |

> ⚠️ O usuário **não precisa** informar `data_criacao` nem `data_atualizacao`. Esses campos são gerenciados automaticamente pela aplicação.

---

## 🚀 Endpoints da API

### 🟢 `POST /tarefas` — Criar uma tarefa

Cria uma nova tarefa. O `id`, `concluida`, `data_criacao` e `data_atualizacao` são definidos automaticamente.

**Corpo da requisição:**
```json
{
    "titulo": "Estudar Python",
    "descricao": "Revisar funções e classes",
    "tags": ["python", "estudos"]
}
```

---

### 🔵 `GET /tarefas` — Listar todas as tarefas

Retorna todas as tarefas cadastradas, com suporte a filtros, ordenação e paginação via Query Parameters.

```
GET /tarefas
```

---

### 🔵 `GET /tarefas/{id}` — Consultar tarefa específica

Retorna os dados de uma tarefa pelo seu identificador.

```
GET /tarefas/5
```

> Caso a tarefa não exista, a API retorna **404 Not Found**.

---

### 🟡 `PUT /tarefas/{id}` — Atualizar uma tarefa

Atualiza os dados de uma tarefa existente. O campo `data_atualizacao` é atualizado automaticamente.

**Corpo da requisição:**
```json
{
    "titulo": "Estudar FastAPI",
    "descricao": "Estudar rotas, parâmetros e respostas",
    "concluida": true,
    "tags": ["python", "fastapi"]
}
```

---

### 🔴 `DELETE /tarefas/{id}` — Excluir uma tarefa

Remove uma tarefa pelo identificador.

```
DELETE /tarefas/5
```

> Caso a tarefa não exista, é retornado um erro adequado.

---

## 🔍 Query Parameters — Filtragem, Ordenação e Paginação

### Filtros disponíveis

| Parâmetro | Tipo | Descrição | Exemplo |
|-----------|------|-----------|---------|
| `concluida` | `boolean` | Filtra por situação | `?concluida=true` |
| `tag` | `string` | Filtra por etiqueta | `?tag=python` |
| `titulo` | `string` | Busca parcial no título | `?titulo=python` |
| `data_inicio` | `date` | Início do período de criação | `?data_inicio=2026-09-01` |
| `data_fim` | `date` | Fim do período de criação | `?data_fim=2026-09-09` |

### Ordenação

| Parâmetro | Valores aceitos | Descrição |
|-----------|----------------|-----------|
| `ordenar_por` | `id`, `titulo`, `data_criacao`, `data_atualizacao` | Campo de ordenação |
| `ordem` | `asc`, `desc` | Direção da ordenação |

### Paginação

| Parâmetro | Tipo | Descrição |
|-----------|------|-----------|
| `pagina` | `int` | Número da página desejada |
| `limite` | `int` | Quantidade máxima de itens por página |

**Resposta paginada:**
```json
{
    "pagina": 2,
    "limite": 10,
    "total": 35,
    "tarefas": []
}
```

---

## 💡 Exemplos de Uso

```bash
# Listar todas as tarefas
GET /tarefas

# Tarefas ainda não concluídas
GET /tarefas?concluida=false

# Tarefas com a tag "python"
GET /tarefas?tag=python

# Busca por título contendo "python"
GET /tarefas?titulo=python

# Filtros combinados: pendentes com tag python
GET /tarefas?concluida=false&tag=python

# Filtros + ordenação + paginação
GET /tarefas?concluida=false&tag=python&ordenar_por=data_criacao&ordem=desc&pagina=1&limite=10

# Ordenar da mais antiga para a mais recente
GET /tarefas?ordenar_por=data_criacao&ordem=asc

# Consulta por período
GET /tarefas?data_inicio=2026-09-01&data_fim=2026-09-09
```

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|-----------|-----------|
| [Python 3.11+](https://www.python.org/) | Linguagem de programação |
| [FastAPI](https://fastapi.tiangolo.com/) | Framework para construção da API REST |
| [Pydantic](https://docs.pydantic.dev/) | Validação e serialização de dados |
| [Uvicorn](https://www.uvicorn.org/) | Servidor ASGI para execução da aplicação |
| [AnyDesk](https://anydesk.com/) | Ferramenta de colaboração remota |

---

## ⚙️ Como Executar o Projeto

### Pré-requisitos

- Python 3.11 ou superior instalado
- `pip` disponível no terminal

### Instalação

```bash
# Clone o repositório
git clone https://github.com/gomes738/todo-list-api-jivago.git
cd todo-list-api-jivago

# Crie e ative o ambiente virtual
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate

# Instale as dependências
pip install fastapi uvicorn
```

### Execução

```bash
uvicorn main:app --reload
```

A API estará disponível em: **http://127.0.0.1:8000**

### Documentação Interativa

O FastAPI gera automaticamente a documentação da API:

| Interface | URL |
|-----------|-----|
| **Swagger UI** | http://127.0.0.1:8000/docs |
| **Redoc** | http://127.0.0.1:8000/redoc |

---

## 📁 Estrutura do Projeto

```
todo-list-api-jivago/
├── main.py          # Arquivo principal com as rotas da API
├── schemas.py       # Modelos Pydantic (schemas de dados)
└── README.md        # Documentação do projeto
```

---

<div align="center">

Desenvolvido para fins acadêmicos — **Programação para Internet II**

</div>
