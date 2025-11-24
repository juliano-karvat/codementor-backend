# src/app/api/api_v1.py

from fastapi import APIRouter

from src.app.api.routers import (
    auth,
    quizzes,
    perguntas,
    opcoes,
    respostas,
    desempenho,
    recomendacao,
    materiais,
    ia, temas,
)

api_router = APIRouter()

# -------------------------
# Rotas principais
# -------------------------
api_router.include_router(auth.router,          prefix="/auth",        tags=["Auth"])
api_router.include_router(quizzes.router,       prefix="/quizzes",     tags=["Quizzes"])
api_router.include_router(perguntas.router,     prefix="/perguntas",   tags=["Perguntas"])
api_router.include_router(opcoes.router,        prefix="/opcoes",      tags=["Opções"])
api_router.include_router(respostas.router,     prefix="/respostas",   tags=["Respostas"])
api_router.include_router(desempenho.router,    prefix="/desempenho",  tags=["Desempenho"])
api_router.include_router(recomendacao.router,  prefix="/recomendacao",tags=["Recomendação"])
api_router.include_router(materiais.router,     prefix="/materiais",   tags=["Materiais"])
api_router.include_router(temas.router,         prefix="/temas", tags=["Temas"])


# -------------------------
# Inteligência Artificial
# -------------------------
api_router.include_router(ia.router,            prefix="/ia",          tags=["Inteligência Artificial"])
