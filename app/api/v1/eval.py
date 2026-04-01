"""
API Router для Оценка качества ответов.
Этот слой отвечает только за прием запросов (HTTP) и возврат ответов,
делегируя всю работу в слой Workflows или Services. Без бизнес-логики.
"""

from fastapi import APIRouter

# Маршрутизатор для eval 
router = APIRouter()

@router.post("/", summary="Оценка качества ответов")
async def stub_eval_endpoint():
    """
    Заглушка для Оценка качества ответов.
    В будущем здесь будет вызов workflow или domain service.
    """
    # TODO: Реализовать логику вызова нижележащего слоя.
    raise NotImplementedError("Этот маршрут пока не реализован. (Слой API)")
