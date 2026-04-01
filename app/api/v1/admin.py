"""
API Router для Администрирование системы.
Этот слой отвечает только за прием запросов (HTTP) и возврат ответов,
делегируя всю работу в слой Workflows или Services. Без бизнес-логики.
"""

from fastapi import APIRouter

# Маршрутизатор для admin 
router = APIRouter()

@router.post("/", summary="Администрирование системы")
async def stub_admin_endpoint():
    """
    Заглушка для Администрирование системы.
    В будущем здесь будет вызов workflow или domain service.
    """
    # TODO: Реализовать логику вызова нижележащего слоя.
    raise NotImplementedError("Этот маршрут пока не реализован. (Слой API)")
