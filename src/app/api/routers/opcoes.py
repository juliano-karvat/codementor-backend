from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import OpcaoCreate, OpcaoRead
from src.app.crud.opcoes import create_opcao, list_opcoes_by_pergunta, get_opcao, delete_opcao

router = APIRouter()


@router.post("/", response_model=OpcaoRead)
def create(data: OpcaoCreate, db: Session = Depends(get_db)):
    return create_opcao(db, data.pergunta_id, data.texto, data.correta)


@router.get("/pergunta/{pergunta_id}", response_model=list[OpcaoRead])
def list_by_pergunta(pergunta_id: int, db: Session = Depends(get_db)):
    return list_opcoes_by_pergunta(db, pergunta_id)


@router.get("/{opcao_id}", response_model=OpcaoRead)
def get_one(opcao_id: int, db: Session = Depends(get_db)):
    return get_opcao(db, opcao_id)


@router.delete("/{opcao_id}")
def delete(opcao_id: int, db: Session = Depends(get_db)):
    return delete_opcao(db, opcao_id)
