# src/app/api/routers/ia.py

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from src.app.db.session import get_db
from src.app.services.ia_service import (
    processar_mensagem_ia,
    gerar_explicacao_passos,
    gerar_quiz_automatico
)

router = APIRouter(prefix="/ia", tags=["IA"])

@router.post("/chat")
def chat_openai(usuario_id: int, tema_id: int, mensagem: str, db: Session = Depends(get_db)):
    """
    Chat que usa OpenAI por padrão (configurado no ai_service).
    """
    return processar_mensagem_ia(db=db, usuario_id=usuario_id, tema_id=tema_id, mensagem=mensagem, backend="openai")

@router.post("/chat/local")
def chat_local(usuario_id: int, tema_id: int, mensagem: str, db: Session = Depends(get_db)):
    """
    Chat usando inferência local (transformers).
    """
    return processar_mensagem_ia(db=db, usuario_id=usuario_id, tema_id=tema_id, mensagem=mensagem, backend="local")

@router.get("/explain")
def explain(topic: str = Query(..., description="Tema ou tópico para explicar"), backend: Optional[str] = "openai"):
    """
    Explicação passo-a-passo do tópico.
    backend: 'openai' ou 'local'
    """
    text = gerar_explicacao_passos(topic, backend=backend)
    return {"topic": topic, "explanation": text}

@router.post("/quiz")
def generate_quiz(topic: str, num: int = 5, backend: Optional[str] = "openai"):
    """
    Gera quiz automático (JSON).
    """
    quiz = gerar_quiz_automatico(topic, num_perguntas=num, backend=backend)
    return quiz
