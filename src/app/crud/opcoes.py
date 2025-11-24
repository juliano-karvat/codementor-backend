from sqlalchemy.orm import Session
from src.app.models.models import Opcao


# ============================
# OPÇÃO
# ============================

def create_opcao(db: Session, pergunta_id: int, texto: str, correta: bool = False):
    opcao = Opcao(
        pergunta_id=pergunta_id,
        texto=texto,
        correta=correta
    )
    db.add(opcao)
    db.commit()
    db.refresh(opcao)
    return opcao


def get_opcao(db: Session, opcao_id: int):
    return db.query(Opcao).filter(Opcao.id == opcao_id).first()


def list_opcoes_by_pergunta(db: Session, pergunta_id: int):
    return db.query(Opcao).filter(Opcao.pergunta_id == pergunta_id).all()


def delete_opcao(db: Session, opcao_id: int):
    opcao = get_opcao(db, opcao_id)
    if opcao:
        db.delete(opcao)
        db.commit()
    return opcao
