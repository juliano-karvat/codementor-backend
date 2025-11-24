import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_create_opcoes():
    async with AsyncClient(app=app, base_url="http://test") as ac:

        quiz = {"titulo": "História", "tema_id": 3}
        q = await ac.post("/quizzes/", json=quiz)
        quiz_id = q.json()["id"]

        p = await ac.post("/perguntas/", json={
            "quiz_id": quiz_id,
            "enunciado": "Quem descobriu o Brasil?"
        })
        pergunta_id = p.json()["id"]

        opcao = {
            "pergunta_id": pergunta_id,
            "texto": "Pedro Álvares Cabral",
            "correta": True
        }

        r = await ac.post("/opcoes/", json=opcao)
        assert r.status_code == 200
        assert r.json()["texto"] == "Pedro Álvares Cabral"
