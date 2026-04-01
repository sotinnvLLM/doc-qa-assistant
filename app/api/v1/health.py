"""
API Router для проверок работоспособности сервиса.
"""

from fastapi import APIRouter

router = APIRouter()

@router.get("/health", summary="Проверка статуса сервиса")
async def health_check():
    """
    Базовая проверка, работает ли приложение.
    """
    # Возвращаем простой статус OK, чтобы внешние системы могли пинговать нас.
    return {"status": "ok", "message": "Service is running"}
