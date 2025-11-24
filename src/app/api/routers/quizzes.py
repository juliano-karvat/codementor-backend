from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import QuizCreate, QuizRead
from src.app.crud.quizzes import create_quiz, list_quizzes, get_quiz, delete_quiz

router = APIRouter()


@router.post("/", response_model=QuizRead)
def create(data: QuizCreate, db: Session = Depends(get_db)):
    return create_quiz(db, data.titulo, data.tema_id)


@router.get("/", response_model=list[QuizRead])
def list_all(db: Session = Depends(get_db)):
    return list_quizzes(db)


@router.get("/{quiz_id}", response_model=QuizRead)
def get_one(quiz_id: int, db: Session = Depends(get_db)):
    return get_quiz(db, quiz_id)


@router.delete("/{quiz_id}")
def delete(quiz_id: int, db: Session = Depends(get_db)):
    return delete_quiz(db, quiz_id)
