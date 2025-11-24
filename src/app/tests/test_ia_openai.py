import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_ia_openai_chat():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/ia/ia/chat", json={
            "usuario_id": 1,
            "tema_id": 1,
            "mensagem": "Explique fotossíntese"
        })
        assert r.status_code == 200
        assert "resposta" in r.json()
