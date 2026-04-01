"""
Smoke test (тест запуска).
Проверяет, что приложение собирается структурно и не падает при импортах.
"""

import pytest

def test_app_imports_successfully():
    """
    Тест проверяет, что базовый модуль может быть импортирован.
    Успешный импорт означает, что код хотя бы синтаксически корректен и структура папок правильная.
    """
    try:
        # Пытаемся импортировать приложение
        from app.main import app
        assert app is not None
        assert app.title == "Document QA Assistant"
    except Exception as e:
        # Если импорт падает, тест провален
        pytest.fail(f"Сбой при попытке импорта main модуля: {e}")
