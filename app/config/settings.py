"""
Настройки приложения.
Здесь загружаются переменные окружения и конфигурации.
Слой не зависит от бизнес-логики.
"""

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Класс для управления настройками приложения.
    Пока это лишь заготовка (placeholder) для будущих конфигураций.
    """
    app_name: str = "Document QA Assistant"
    # Добавьте сюда параметры типа DATABASE_URL или API ключи в будущем

settings = Settings()
