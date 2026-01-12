from fastapi import APIRouter
from app.api.v1.endpoints import atleta, categoria, centro_treinamento

api_router = APIRouter()
api_router.include_router(atleta.router, prefix="/atletas", tags=["Atletas"])
api_router.include_router(categoria.router, prefix="/categorias", tags=["Categorias"])
api_router.include_router(centro_treinamento.router, prefix="/centros-treinamento", tags=["Centros de Treinamento"])
