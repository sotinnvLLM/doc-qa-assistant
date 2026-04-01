"""
API Router для Управление документами.
Этот слой отвечает только за прием запросов (HTTP) и возврат ответов,
делегируя всю работу в слой Workflows или Services. Без бизнес-логики.
"""

from fastapi import APIRouter

# Маршрутизатор для documents 
router = APIRouter()

@router.post("/", summary="Управление документами")
async def stub_documents_endpoint():
    """
    Заглушка для Управление документами.
    В будущем здесь будет вызов workflow или domain service.
    """
    # TODO: Реализовать логику вызова нижележащего слоя.
    raise NotImplementedError("Этот маршрут пока не реализован. (Слой API)")
