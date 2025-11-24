import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_create_and_get_quiz():
    async with AsyncClient(app=app, base_url="http://test") as ac:

        quiz = {"titulo": "Matemática Básica", "tema_id": 1}

        r = await ac.post("/quizzes/", json=quiz)
        assert r.status_code == 200
        quiz_id = r.json()["id"]

        r = await ac.get(f"/quizzes/{quiz_id}")
        assert r.status_code == 200
        assert r.json()["titulo"] == "Matemática Básica"
