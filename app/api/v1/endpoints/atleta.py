from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi_pagination import Page, paginate
from app.core.database import SessionLocal
from app.models.atleta import Atleta
from app.schemas.atleta import AtletaCreate, AtletaResponse

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", status_code=201)
def create_atleta(atleta: AtletaCreate, db: Session = Depends(get_db)):
    try:
        novo = Atleta(**atleta.dict())
        db.add(novo)
        db.commit()
        db.refresh(novo)
        return novo
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=303,
            detail=f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}"
        )

@router.get("/", response_model=Page[AtletaResponse])
def get_atletas(
    nome: str | None = Query(default=None),
    cpf: str | None = Query(default=None),
    db: Session = Depends(get_db)
):
    query = db.query(Atleta)

    if nome:
        query = query.filter(Atleta.nome.ilike(f"%{nome}%"))

    if cpf:
        query = query.filter(Atleta.cpf == cpf)

    atletas = query.all()

    response = [
        AtletaResponse(
            nome=a.nome,
            categoria=a.categoria.nome,
            centro_treinamento=a.centro_treinamento.nome
        )
        for a in atletas
    ]

    return paginate(response)
