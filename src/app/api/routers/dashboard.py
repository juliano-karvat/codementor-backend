# src/app/api/routers/dashboard.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.app.db.session import get_db
from src.app.crud import desempenho as crud_desempenho
from src.app.crud import recomendacao as crud_recomendacao

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/{usuario_id}")
def dashboard(usuario_id: int, db: Session = Depends(get_db)):
    # resumo de desempenho por tema
    desempenhos = crud_desempenho.list_by_user(db, usuario_id)
    # recomendações ativas
    recs = crud_recomendacao.list_by_user(db, usuario_id)
    return {
        "usuario_id": usuario_id,
        "desempenhos": [ {
            "tema_id": d.tema_id,
            "percentual": d.percentual_acertos,
            "acertos": d.acertos,
            "erros": d.erros
        } for d in desempenhos],
        "recomendacoes": [ {
            "tema_id": r.tema_id,
            "material_id": r.material_id
        } for r in recs]
    }
