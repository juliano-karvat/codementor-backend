from sqlalchemy.orm import Session
from src.app.models.models import Quiz, Pergunta, Opcao


# ============================
# QUIZ
# ============================

def create_quiz(db: Session, titulo: str, tema_id: int):
    quiz = Quiz(titulo=titulo, tema_id=tema_id)
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    return quiz


def get_quiz(db: Session, quiz_id: int):
    return db.query(Quiz).filter(Quiz.id == quiz_id).first()


def list_quizzes(db: Session):
    return db.query(Quiz).all()


def delete_quiz(db: Session, quiz_id: int):
    quiz = get_quiz(db, quiz_id)
    if quiz:
        db.delete(quiz)
        db.commit()
    return quiz
