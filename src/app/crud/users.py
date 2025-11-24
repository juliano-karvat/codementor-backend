from sqlalchemy.orm import Session
from src.app.models.models import Usuario
from src.app.core.security import hash_password

def get_by_email(db: Session, email: str):
    return db.query(Usuario).filter(Usuario.email == email).first()

def create(db: Session, nome: str, email: str, senha: str):
    user = Usuario(nome=nome, email=email, senha_hash=hash_password(senha))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
