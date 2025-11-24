from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import TemaCreate, TemaRead
from src.app.crud.temas import create_tema, list_temas, get_tema, delete_tema

router = APIRouter()


@router.post("/", response_model=TemaRead)
def create(data: TemaCreate, db: Session = Depends(get_db)):
    return create_tema(db, data.nome, data.descricao)


@router.get("/", response_model=list[TemaRead])
def list_all(db: Session = Depends(get_db)):
    return list_temas(db)


@router.get("/{tema_id}", response_model=TemaRead)
def get_one(tema_id: int, db: Session = Depends(get_db)):
    tema = get_tema(db, tema_id)
    if not tema:
        raise HTTPException(404, "Tema não encontrado")
    return tema


@router.delete("/{tema_id}")
def delete(tema_id: int, db: Session = Depends(get_db)):
    tema = delete_tema(db, tema_id)
    if not tema:
        raise HTTPException(404, "Tema não encontrado")
    return {"detail": "Tema removido com sucesso"}
