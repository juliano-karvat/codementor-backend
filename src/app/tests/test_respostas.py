import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_responder_pergunta():
    async with AsyncClient(app=app, base_url="http://test") as ac:

        # user
        user = await ac.post("/auth/register", json={
            "nome": "Aluno",
            "email": "aluno@a.com",
            "senha": "123"
        })
        user_id = user.json()["id"]

        # quiz/pergunta/opção
        quiz = await ac.post("/quizzes/", json={"titulo": "Test", "tema_id": 1})
        quiz_id = quiz.json()["id"]

        p = await ac.post("/perguntas/", json={
            "quiz_id": quiz_id,
            "enunciado": "2 + 2 = ?"
        })
        per_id = p.json()["id"]

        op = await ac.post("/opcoes/", json={
            "pergunta_id": per_id,
            "texto": "4",
            "correta": True
        })
        opc_id = op.json()["id"]

        # responder
        r = await ac.post(f"/respostas/{user_id}", json={
            "pergunta_id": per_id,
            "opcao_id": opc_id
        })
        assert r.status_code == 200
