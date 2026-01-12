from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Atleta(Base):
    __tablename__ = "atletas"

    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    cpf = Column(String, unique=True, nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    centro_treinamento_id = Column(Integer, ForeignKey("centros_treinamento.id"))

    categoria = relationship("Categoria")
    centro_treinamento = relationship("CentroTreinamento")
