import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_create_and_list_perguntas():
    async with AsyncClient(app=app, base_url="http://test") as ac:

        quiz = {"titulo": "Geografia", "tema_id": 2}
        quiz_res = await ac.post("/quizzes/", json=quiz)
        quiz_id = quiz_res.json()["id"]

        pergunta = {
            "quiz_id": quiz_id,
            "enunciado": "Qual a capital da França?"
        }

        r = await ac.post("/perguntas/", json=pergunta)
        assert r.status_code == 200
        perg_id = r.json()["id"]

        r = await ac.get(f"/perguntas/quiz/{quiz_id}")
        assert r.status_code == 200
        assert len(r.json()) == 1
