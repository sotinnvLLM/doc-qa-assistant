"""
API Router для Ответы на вопросы пользователя.
Этот слой отвечает только за прием запросов (HTTP) и возврат ответов,
делегируя всю работу в слой Workflows или Services. Без бизнес-логики.
"""

from fastapi import APIRouter

# Маршрутизатор для ask 
router = APIRouter()

@router.post("/", summary="Ответы на вопросы пользователя")
async def stub_ask_endpoint():
    """
    Заглушка для Ответы на вопросы пользователя.
    В будущем здесь будет вызов workflow или domain service.
    """
    # TODO: Реализовать логику вызова нижележащего слоя.
    raise NotImplementedError("Этот маршрут пока не реализован. (Слой API)")
