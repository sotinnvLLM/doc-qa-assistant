"""
Точка входа приложения (Entrypoint).
Этот модуль инициализирует приложение (например, FastAPI) и подключает базовые маршруты.
Здесь не должно быть бизнес-логики.
"""

from fastapi import FastAPI
from app.api.v1 import health, ask, documents, search, eval, admin

# Инициализируем FastAPI приложение. Пока это только каркас.
app = FastAPI(
    title="Document QA Assistant",
    description="Минимальный каркас для RAG системы",
    version="0.1.0"
)

# Подключаем маршруты API 
app.include_router(health.router, prefix="/api/v1", tags=["Health"])
app.include_router(ask.router, prefix="/api/v1/ask", tags=["Ask"])
app.include_router(documents.router, prefix="/api/v1/documents", tags=["Documents"])
app.include_router(search.router, prefix="/api/v1/search", tags=["Search"])
app.include_router(eval.router, prefix="/api/v1/eval", tags=["Evaluation"])
app.include_router(admin.router, prefix="/api/v1/admin", tags=["Admin"])
