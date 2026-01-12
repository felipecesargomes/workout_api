from sqlalchemy import Column, Integer, String
from app.core.database import Base

class CentroTreinamento(Base):
    __tablename__ = "centros_treinamento"

    id = Column(Integer, primary_key=True)
    nome = Column(String, unique=True, nullable=False)
    endereco = Column(String, nullable=False)
