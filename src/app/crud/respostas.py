from sqlalchemy.orm import Session
from src.app.models.models import Resposta, Opcao, Pergunta, Quiz
from src.app.crud.desempenho import update_stats


# ======================================================
# REGISTRAR UMA RESPOSTA
# ======================================================

def responder_pergunta(
    db: Session,
    usuario_id: int,
    pergunta_id: int,
    opcao_id: int
):
    # -------------------------
    # Verificar se a opção existe
    # -------------------------
    opcao = db.query(Opcao).filter(Opcao.id == opcao_id).first()
    if not opcao:
        raise ValueError("Opção inexistente.")

    # -------------------------
    # Verificar se pertence à pergunta correta
    # -------------------------
    if opcao.pergunta_id != pergunta_id:
        raise ValueError("Esta opção não pertence à pergunta informada.")

    # -------------------------
    # Verificar acerto
    # -------------------------
    acertou = opcao.correta

    # -------------------------
    # Criar registro da resposta
    # -------------------------
    resposta = Resposta(
        usuario_id=usuario_id,
        pergunta_id=pergunta_id,
        opcao_id=opcao_id,
        correta=acertou
    )

    db.add(resposta)
    db.commit()
    db.refresh(resposta)

    # -------------------------
    # Atualizar desempenho do usuário
    # -------------------------
    pergunta = db.query(Pergunta).filter(Pergunta.id == pergunta_id).first()
    quiz = db.query(Quiz).filter(Quiz.id == pergunta.quiz_id).first()

    update_stats(
        db=db,
        usuario_id=usuario_id,
        tema_id=quiz.tema_id,
        acertou=acertou
    )

    return resposta


# ======================================================
# LISTAR TODAS RESPOSTAS DE UM USUÁRIO
# ======================================================

def list_respostas_usuario(db: Session, usuario_id: int):
    return (
        db.query(Resposta)
        .filter(Resposta.usuario_id == usuario_id)
        .all()
    )


# ======================================================
# LISTAR RESPOSTAS POR PERGUNTA
# ======================================================

def list_respostas_pergunta(db: Session, pergunta_id: int):
    return (
        db.query(Resposta)
        .filter(Resposta.pergunta_id == pergunta_id)
        .all()
    )
