import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_ia_chat_local():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/ia/ia/chat/local", json={
            "mensagem": "Olá IA local!"
        })
        assert r.status_code == 200
        assert "resposta" in r.json()
