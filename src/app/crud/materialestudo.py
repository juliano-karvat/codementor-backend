# src/app/crud/materialestudo.py
from sqlalchemy.orm import Session
from src.app.models.models import MaterialEstudo

def get_by_tema(db: Session, tema_id: int):
    return db.query(MaterialEstudo).filter(MaterialEstudo.tema_id == tema_id).all()

def get_all(db: Session):
    return db.query(MaterialEstudo).all()

def get(db: Session, material_id: int):
    return db.query(MaterialEstudo).filter(MaterialEstudo.id == material_id).first()
