import pytest
from httpx import AsyncClient
from src.app.main import app

@pytest.mark.asyncio
async def test_get_desempenho():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/desempenho/1")
        assert r.status_code in [200, 404]
