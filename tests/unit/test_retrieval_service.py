"""
Unit test (модульный тест).
Тестирует бизнес-логику в изоляции, без обращения к базе данных или сети.
"""

import pytest
from app.domain.services.retrieval_service import RetrievalService

def test_retrieval_service_placeholder():
    """
    Временный тест-заглушка для бизнес-сервиса (RetrievalService).
    Проверяет, что нереализованный метод кидает ожидаемую ошибку.
    """
    # Инициализируем сервис
    service = RetrievalService()
    
    # Ожидаем, что вызов метода пока приведет к ошибке отсутствующей реализации
    with pytest.raises(NotImplementedError):
        service.perform_action()
