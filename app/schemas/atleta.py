from pydantic import BaseModel

class AtletaCreate(BaseModel):
    nome: str
    cpf: str
    categoria_id: int
    centro_treinamento_id: int

class AtletaResponse(BaseModel):
    nome: str
    categoria: str
    centro_treinamento: str
