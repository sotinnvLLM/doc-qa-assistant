"""
API Router для Поиск по базе знаний.
Этот слой отвечает только за прием запросов (HTTP) и возврат ответов,
делегируя всю работу в слой Workflows или Services. Без бизнес-логики.
"""

from fastapi import APIRouter

# Маршрутизатор для search 
router = APIRouter()

@router.post("/", summary="Поиск по базе знаний")
async def stub_search_endpoint():
    """
    Заглушка для Поиск по базе знаний.
    В будущем здесь будет вызов workflow или domain service.
    """
    # TODO: Реализовать логику вызова нижележащего слоя.
    raise NotImplementedError("Этот маршрут пока не реализован. (Слой API)")
