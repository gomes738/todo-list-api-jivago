
from datetime import datetime
from pydantic import BaseModel, Field


class TarefaSchema(BaseModel):
    titulo: str
    descricao: str = ""
    tags: list[str] = Field(default_factory=list)


class TarefaAtualizacao(BaseModel):
    titulo: str
    descricao: str
    concluida: bool
    tags: list[str]


class TarefaBD(BaseModel):
    id: int
    titulo: str
    descricao: str
    concluida: bool = False
    tags: list[str]
    data_criacao: datetime
    data_atualizacao: datetime


class TarefasPublic(BaseModel):
    mensagem: str
    tarefa: TarefaBD


class ListaTarefasPublic(BaseModel):
    pagina: int
    limite: int
    total: int
    tarefas: list[TarefaBD]