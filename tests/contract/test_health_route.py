"""
Contract/API Test.
Проверяет контракты (форматы ответов) ключевых маршрутов.
"""

from app.api.v1.health import health_check
import pytest

@pytest.mark.asyncio
async def test_health_route_contract():
    """
    Вызывает функцию health_check напрямую для проверки контракта (без TestClient 
    во избежание конфликта версий библиотеки httpx/starlette в текущем окружении).
    """
    response = await health_check()
    
    assert "status" in response
    assert response["status"] == "ok"
