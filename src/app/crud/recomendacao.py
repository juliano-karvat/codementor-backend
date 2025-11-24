from sqlalchemy.orm import Session
from src.app.models.models import Recomendacao


# =======================================================
# BUSCAR RECOMENDAÇÃO POR USUÁRIO + TEMA + MATERIAL
# =======================================================

def get_recomendacao(db: Session, usuario_id: int, tema_id: int, material_id: int):
    return (
        db.query(Recomendacao)
        .filter(
            Recomendacao.usuario_id == usuario_id,
            Recomendacao.tema_id == tema_id,
            Recomendacao.material_id == material_id,
        )
        .first()
    )


# =======================================================
# CRIAR RECOMENDAÇÃO (SEM DUPLICAR)
# =======================================================

def create_recomendacao(db: Session, usuario_id: int, tema_id: int, material_id: int):
    existente = get_recomendacao(db, usuario_id, tema_id, material_id)
    if existente:
        return existente  # evita duplicar recomendações

    rec = Recomendacao(
        usuario_id=usuario_id,
        tema_id=tema_id,
        material_id=material_id,
        gerado_por="regra",
    )
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec


# =======================================================
# LISTAR RECOMENDAÇÕES DE UM USUÁRIO
# =======================================================

def list_by_user(db: Session, usuario_id: int):
    return db.query(Recomendacao).filter(Recomendacao.usuario_id == usuario_id).all()
