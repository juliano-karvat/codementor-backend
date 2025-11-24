# src/app/api/routers/materiais.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.db.session import get_db
from src.app.crud import materialestudo as crud_materiais

router = APIRouter()

@router.get("/{tema_id}")
def listar_materiais_por_tema(tema_id: int, db: Session = Depends(get_db)):
    return crud_materiais.get_by_tema(db, tema_id)
