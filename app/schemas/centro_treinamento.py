from pydantic import BaseModel

class CentroTreinamentoCreate(BaseModel):
    nome: str
    endereco: str

class CentroTreinamentoResponse(BaseModel):
    id: int
    nome: str
    endereco: str
