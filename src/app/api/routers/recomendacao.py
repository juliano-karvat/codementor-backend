from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import RecomendacaoRead
from src.app.crud.recomendacao import list_by_user

router = APIRouter()


@router.get("/{usuario_id}", response_model=list[RecomendacaoRead])
def listar(usuario_id: int, db: Session = Depends(get_db)):
    return list_by_user(db, usuario_id)
