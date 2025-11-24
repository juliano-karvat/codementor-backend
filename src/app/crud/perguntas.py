from sqlalchemy.orm import Session
from src.app.models.models import Pergunta


# ============================
# PERGUNTA
# ============================

def create_pergunta(db: Session, quiz_id: int, enunciado: str):
    pergunta = Pergunta(quiz_id=quiz_id, enunciado=enunciado)
    db.add(pergunta)
    db.commit()
    db.refresh(pergunta)
    return pergunta


def get_pergunta(db: Session, pergunta_id: int):
    return db.query(Pergunta).filter(Pergunta.id == pergunta_id).first()


def list_perguntas_by_quiz(db: Session, quiz_id: int):
    return db.query(Pergunta).filter(Pergunta.quiz_id == quiz_id).all()


def delete_pergunta(db: Session, pergunta_id: int):
    pergunta = get_pergunta(db, pergunta_id)
    if pergunta:
        db.delete(pergunta)
        db.commit()
    return pergunta
