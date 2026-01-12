from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.core.database import SessionLocal
from app.models.centro_treinamento import CentroTreinamento
from app.schemas.centro_treinamento import CentroTreinamentoCreate, CentroTreinamentoResponse

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CentroTreinamentoResponse, status_code=201)
def create_centro(centro: CentroTreinamentoCreate, db: Session = Depends(get_db)):
    try:
        novo = CentroTreinamento(**centro.dict())
        db.add(novo)
        db.commit()
        db.refresh(novo)
        return novo
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=303, detail="Centro de treinamento já cadastrado")

@router.get("/", response_model=list[CentroTreinamentoResponse])
def get_centros(db: Session = Depends(get_db)):
    return db.query(CentroTreinamento).all()
