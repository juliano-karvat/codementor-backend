from sqlalchemy.orm import Session
from src.app.models.models import Tema


# ============================
# CRIAR TEMA
# ============================
def create_tema(db: Session, nome: str, descricao: str | None):
    tema = Tema(nome=nome, descricao=descricao)
    db.add(tema)
    db.commit()
    db.refresh(tema)
    return tema


# ============================
# LISTAR TODOS OS TEMAS
# ============================
def list_temas(db: Session):
    return db.query(Tema).all()


# ============================
# PEGAR UM TEMA POR ID
# ============================
def get_tema(db: Session, tema_id: int):
    return db.query(Tema).filter(Tema.id == tema_id).first()


# ============================
# DELETAR UM TEMA
# ============================
def delete_tema(db: Session, tema_id: int):
    tema = get_tema(db, tema_id)
    if tema:
        db.delete(tema)
        db.commit()
    return tema
