from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import PerguntaCreate, PerguntaRead
from src.app.crud.perguntas import create_pergunta, list_perguntas_by_quiz, get_pergunta, delete_pergunta

router = APIRouter()


@router.post("/", response_model=PerguntaRead)
def create(data: PerguntaCreate, db: Session = Depends(get_db)):
    return create_pergunta(db, data.quiz_id, data.enunciado)


@router.get("/quiz/{quiz_id}", response_model=list[PerguntaRead])
def list_by_quiz(quiz_id: int, db: Session = Depends(get_db)):
    return list_perguntas_by_quiz(db, quiz_id)


@router.get("/{pergunta_id}", response_model=PerguntaRead)
def get_one(pergunta_id: int, db: Session = Depends(get_db)):
    return get_pergunta(db, pergunta_id)


@router.delete("/{pergunta_id}")
def delete(pergunta_id: int, db: Session = Depends(get_db)):
    return delete_pergunta(db, pergunta_id)
