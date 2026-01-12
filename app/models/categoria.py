from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True)
    nome = Column(String, unique=True, nullable=False)
