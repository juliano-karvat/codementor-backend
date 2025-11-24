from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import ResponderInput, RespostaRead
from src.app.crud.respostas import responder_pergunta, list_respostas_usuario

router = APIRouter()


@router.post("/{usuario_id}", response_model=RespostaRead)
def responder(usuario_id: int, data: ResponderInput, db: Session = Depends(get_db)):
    try:
        return responder_pergunta(
            db=db,
            usuario_id=usuario_id,
            pergunta_id=data.pergunta_id,
            opcao_id=data.opcao_id,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{usuario_id}", response_model=list[RespostaRead])
def listar(usuario_id: int, db: Session = Depends(get_db)):
    return list_respostas_usuario(db, usuario_id)
