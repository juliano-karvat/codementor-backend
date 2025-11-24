import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_register_and_login():
    async with AsyncClient(app=app, base_url="http://test") as ac:

        # register
        r = await ac.post("/auth/register", json={
            "nome": "Teste",
            "email": "teste@example.com",
            "senha": "123"
        })
        assert r.status_code == 200
        data = r.json()
        assert data["email"] == "teste@example.com"

        # login
        r = await ac.post("/auth/login", json={
            "email": "teste@example.com",
            "senha": "123"
        })
        assert r.status_code == 200
        token = r.json()["access_token"]
        assert token is not None
