from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import DesempenhoRead
from src.app.crud.desempenho import list_by_user

router = APIRouter()


@router.get("/{usuario_id}", response_model=list[DesempenhoRead])
def desempenho(usuario_id: int, db: Session = Depends(get_db)):
    return list_by_user(db, usuario_id)
