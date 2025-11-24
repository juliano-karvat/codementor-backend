from sqlalchemy.orm import Session
from src.app.models.models import Desempenho


# =======================================================
# OBTER DESEMPENHO POR USUÁRIO + TEMA
# (Função oficial usada pela IA)
# =======================================================

def get_by_usuario_tema(db: Session, usuario_id: int, tema_id: int):
    return (
        db.query(Desempenho)
        .filter(
            Desempenho.usuario_id == usuario_id,
            Desempenho.tema_id == tema_id
        )
        .first()
    )


# =======================================================
# ALIAS para compatibilidade (opcional)
# =======================================================

def get_desempenho(db: Session, usuario_id: int, tema_id: int):
    return get_by_usuario_tema(db, usuario_id, tema_id)


# =======================================================
# ATUALIZAR ESTATÍSTICAS (ERROS, ACERTOS, PERCENTUAL)
# =======================================================

def update_stats(db: Session, usuario_id: int, tema_id: int, acertou: bool):
    desempenho = get_by_usuario_tema(db, usuario_id, tema_id)

    # cria se não existir
    if not desempenho:
        desempenho = Desempenho(
            usuario_id=usuario_id,
            tema_id=tema_id,
            total_perguntas=0,
            acertos=0,
            erros=0,
            percentual_acertos=0.0,
        )
        db.add(desempenho)

    desempenho.total_perguntas += 1

    if acertou:
        desempenho.acertos += 1
    else:
        desempenho.erros += 1

    # recalcula percentual
    desempenho.percentual_acertos = (
        desempenho.acertos / desempenho.total_perguntas
        if desempenho.total_perguntas > 0 else 0
    )

    db.commit()
    db.refresh(desempenho)
    return desempenho


# =======================================================
# LISTAR DESEMPENHO POR USUÁRIO
# =======================================================

def list_by_user(db: Session, usuario_id: int):
    return (
        db.query(Desempenho)
        .filter(Desempenho.usuario_id == usuario_id)
        .all()
    )
