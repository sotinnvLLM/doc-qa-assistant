import os
from pathlib import Path

# Template generator for standard boilerplate files
def write_file(path_str, content):
    p = Path(path_str)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# -- BASE TEMPLATES --

INIT_TEMPLATE = '"""\nИнициализация пакета. Здесь могут быть экспорты, чтобы упростить импорты.\n"""\n'

MAIN_TEMPLATE = '''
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
'''

SETTINGS_TEMPLATE = '''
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
'''

# -- API TEMPLATES --
def api_route_template(name, endpoint, description):
    return f'''
"""
API Router для {description}.
Этот слой отвечает только за прием запросов (HTTP) и возврат ответов,
делегируя всю работу в слой Workflows или Services. Без бизнес-логики.
"""

from fastapi import APIRouter

# Маршрутизатор для {name} 
router = APIRouter()

@router.post("/", summary="{description}")
async def stub_{name}_endpoint():
    """
    Заглушка для {description}.
    В будущем здесь будет вызов workflow или domain service.
    """
    # TODO: Реализовать логику вызова нижележащего слоя.
    raise NotImplementedError("Этот маршрут пока не реализован. (Слой API)")
'''

HEALTH_TEMPLATE = '''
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
'''

# -- WORKFLOWS TEMPLATES --
def workflow_template(name, description):
    return f'''
"""
Сценарий (Workflow): {description}.
В этом слое координируется работа различных сервисов предметной области (Domain Services)
для выполнения конкретного пользовательского сценария (Use Case).
"""

class {name}:
    """
    Класс-заготовка для workflow '{description}'.
    Он будет принимать входные данные из API, обращаться к доменным сервисам 
    и возвращать результат.
    """
    
    def __init__(self):
        """
        Инициализация workflow. 
        Сюда будут инжектироваться (DI) зависимости: domain services, ports и т.д.
        """
        pass
        
    def execute(self, *args, **kwargs):
        """
        Главный метод выполнения сценария.
        """
        # Пока здесь нет бизнес-логики. Возвращает ошибку, что функционал не реализован.
        raise NotImplementedError("Этот workflow пока не реализован. (Слой Workflows)")
'''

# -- TOOLS TEMPLATES --
def tool_template(name, description):
    return f'''
"""
Инструмент (Tool): {description}.
Инструменты предоставляют специфические возможности для агентов/LLM, 
строго ограниченные своей задачей. Не зависят от UI.
"""

class {name}:
    """
    Класс-инструмент для '{description}'.
    Он оборачивает определенную функциональность, чтобы ее могла использовать языковая модель или агент.
    """
    
    def __init__(self):
        """
        Инициализация инструмента. Возможна передача портов или сервисов,
        необходимых для выполнения задачи этого инструмента.
        """
        pass
        
    def run(self, *args, **kwargs):
        """
        Единственная точка входа для исполнения инструмента.
        """
        # TODO: Добавить логику вызова сервисов для выполнения одной атомарной задачи инструмента.
        raise NotImplementedError("Этот инструмент пока не реализован. (Слой Tools)")
'''

# -- DOMAIN SERVICES TEMPLATES --
def domain_service_template(name, description):
    return f'''
"""
Доменный сервис: {description}.
Этот слой содержит бизнес-логику и оперирует только доменными моделями.
Не знает ничего о HTTP (API), базе данных (Infra) или пользовательском интерфейсе.
"""

class {name}:
    """
    Основная логика для '{description}'.
    """
    
    def __init__(self):
        """
        Конструктор сервиса. Сюда внедряются зависимости (ports / abstractions),
        но не конкретные инфраструктурные реализации.
        """
        pass
        
    def perform_action(self, *args, **kwargs):
        """
        Выполнение бизнес-логики сервиса.
        В дальнейшем сюда добавится логика работы с доменными моделями.
        """
        # TODO: Реализовать бизнес-логику предметной области.
        raise NotImplementedError("Этот доменный сервис пока не реализован. (Слой Domain/Services)")
'''

# -- DOMAIN MODELS TEMPLATES --
def domain_model_template(name, desc):
    return f'''
"""
Доменная сущность: {desc}.
Является чистым объектом, описывающим данные и инварианты предметной области.
Не зависит от фреймворков и БД (нет SQLAlchemy, нет FastAPI).
"""

from pydantic import BaseModel

class {name}(BaseModel):
    """
    Базовая модель для '{desc}'.
    В дальнейшем тут появятся поля (атрибуты сущности) и методы проверки (валидации).
    """
    # TODO: Добавить структуру данных (например, id: str, content: str).
    placeholder_field: str = ""
'''

# -- DOMAIN PORTS TEMPLATES --
def port_template(name, desc):
    return f'''
"""
Порт (Интерфейс): {desc}.
Абстракция инфраструктуры, которую бизнес-логика ожидает использовать.
Инверсия зависимостей: домен описывает порт, инфраструктура реализует его.
"""

from typing import Any
import abc

class {name}(abc.ABC):
    """
    Абстрактный класс порта для '{desc}'.
    Описывает обязательный контракт для любых адаптеров, которые будут его реализовывать.
    """
    
    @abc.abstractmethod
    def do_work(self, *args, **kwargs) -> Any:
        """
        Определяет контракт (сигнатуру), который обязан реализовать инфраструктурный адаптер.
        """
        raise NotImplementedError("Метод порта должен быть переопределен в адаптере.")
'''

# -- INFRA ADAPTERS TEMPLATES --
def infra_adapter_template(name, desc, port_name):
    return f'''
"""
Инфраструктурный адаптер: {desc}.
Реализует специфическую логику взаимодействия с внешним миром
(базы данных, API провайдеров (LLM), очереди).
Является реализацией определенного порта из слоя Domain.
"""

class {name}:
    """
    Адаптер, реализующий интерфейс (порт) `{port_name}` для '{desc}'.
    Зависит от внешних библиотек (например, google-cloud, psycopg2 и т.д.).
    """
    
    def __init__(self):
        """
        Настройка подключения к внешней системе/провайдеру.
        """
        # Пока адаптер не настроен на реальные сервисы.
        pass
        
    def do_work(self, *args, **kwargs):
        """
        Реализация метода, определенного в порту `{port_name}`.
        Здесь происходит вызов реального внешнего API или запроса в БД.
        """
        # TODO: Написать реальную инфраструктурную логику.
        raise NotImplementedError("Этот инфраструктурный адаптер пока не реализован. (Слой Infra)")
'''

# -- TESTS TEMPLATES --
SMOKE_TEST = '''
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
'''

CONTRACT_TEST = '''
"""
Contract/API Test.
Проверяет контракты (форматы ответов) ключевых маршрутов.
"""

from fastapi.testclient import TestClient
from app.main import app

# Создаем клиента для тестов API без запуска реального сервера
client = TestClient(app)

def test_health_route_contract():
    """
    Отправляет GET запрос на health endpoint и проверяет соблюдение контракта ответа.
    """
    # Выполняем тестовый http-запрос
    response = client.get("/api/v1/health")
    
    # Ожидаем успешного статуса
    assert response.status_code == 200
    
    # Проверяем контракт ответа на наличие обязательного поля 'status'
    data = response.json()
    assert "status" in data
    assert data["status"] == "ok"
'''

UNIT_TEST = '''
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
'''


def main():
    root = "c:/demo/1/rag-portfolio/02-doc-qa"
    
    files = {
        # App root
        "app/__init__.py": INIT_TEMPLATE,
        "app/main.py": MAIN_TEMPLATE,
        
        # Config
        "app/config/__init__.py": INIT_TEMPLATE,
        "app/config/settings.py": SETTINGS_TEMPLATE,
        
        # API Routes
        "app/api/__init__.py": INIT_TEMPLATE,
        "app/api/v1/__init__.py": INIT_TEMPLATE,
        "app/api/v1/ask.py": api_route_template("ask", "ask", "Ответы на вопросы пользователя"),
        "app/api/v1/documents.py": api_route_template("documents", "documents", "Управление документами"),
        "app/api/v1/search.py": api_route_template("search", "search", "Поиск по базе знаний"),
        "app/api/v1/eval.py": api_route_template("eval", "eval", "Оценка качества ответов"),
        "app/api/v1/admin.py": api_route_template("admin", "admin", "Администрирование системы"),
        "app/api/v1/health.py": HEALTH_TEMPLATE,
        
        # Workflows
        "app/workflows/__init__.py": INIT_TEMPLATE,
        "app/workflows/ask_question_workflow.py": workflow_template("AskQuestionWorkflow", "Основной сценарий ответа на вопрос пользователя с использованием RAG"),
        "app/workflows/upload_document_workflow.py": workflow_template("UploadDocumentWorkflow", "Сценарий загрузки и обработки нового документа (Ingestion)"),
        "app/workflows/reindex_workflow.py": workflow_template("ReindexWorkflow", "Сценарий переиндексации базы знаний"),
        "app/workflows/evaluate_answer_workflow.py": workflow_template("EvaluateAnswerWorkflow", "Сценарий оценки сгенерированного ответа (метрики качества)"),
        "app/workflows/admin_audit_workflow.py": workflow_template("AdminAuditWorkflow", "Сценарий аудита использования системы администратором"),
        
        # Tools
        "app/tools/__init__.py": INIT_TEMPLATE,
        "app/tools/search_documents_tool.py": tool_template("SearchDocumentsTool", "Поиск релевантных документов в векторной базе данных"),
        "app/tools/fetch_passages_tool.py": tool_template("FetchPassagesTool", "Извлечение конкретных фрагментов текста (passages) из хранилища"),
        "app/tools/answer_with_citations_tool.py": tool_template("AnswerWithCitationsTool", "Генерация ответа со ссылками на источники (цитирование)"),
        "app/tools/get_document_metadata_tool.py": tool_template("GetDocumentMetadataTool", "Получение метаданных конкретного документа"),
        "app/tools/compare_documents_tool.py": tool_template("CompareDocumentsTool", "Сравнение содержания двух или более документов"),
        "app/tools/summarize_document_tool.py": tool_template("SummarizeDocumentTool", "Генерация краткого содержания документа (суммаризация)"),
        "app/tools/reindex_document_tool.py": tool_template("ReindexDocumentTool", "Принудительная переиндексация одного документа"),
        "app/tools/check_access_tool.py": tool_template("CheckAccessTool", "Проверка прав доступа пользователя к фрагменту знаний"),
        
        # Domain Services
        "app/domain/__init__.py": INIT_TEMPLATE,
        "app/domain/services/__init__.py": INIT_TEMPLATE,
        "app/domain/services/ingestion_service.py": domain_service_template("IngestionService", "Оркестрация загрузки документа в систему"),
        "app/domain/services/parsing_service.py": domain_service_template("ParsingService", "Распознавание и парсинг текста из файлов (PDF, Word, etc.)"),
        "app/domain/services/chunking_service.py": domain_service_template("ChunkingService", "Разбивка текста на фрагменты (chunks) для векторизации"),
        "app/domain/services/indexing_service.py": domain_service_template("IndexingService", "Отправка векторов и метаданных в хранилище (индексирование)"),
        "app/domain/services/retrieval_service.py": domain_service_template("RetrievalService", "Извлечение релевантной информации по запросу"),
        "app/domain/services/reranking_service.py": domain_service_template("RerankingService", "Ранжирование результатов поиска для повышения точности"),
        "app/domain/services/answer_service.py": domain_service_template("AnswerService", "Генерация смыслового ответа на основе контекста"),
        "app/domain/services/citation_service.py": domain_service_template("CitationService", "Работа с форматированием ссылок на документы в ответе"),
        "app/domain/services/policy_service.py": domain_service_template("PolicyService", "Проверка бизнес-политик (защита данных, ограничения)"),
        "app/domain/services/evaluation_service.py": domain_service_template("EvaluationService", "Оценка качества Retrieval/Generation"),
        "app/domain/services/audit_service.py": domain_service_template("AuditService", "Запись в аудит-лог важных событий системы"),
        
        # Domain Models
        "app/domain/models/__init__.py": INIT_TEMPLATE,
        "app/domain/models/document.py": domain_model_template("Document", "Представляет структуру документа в системе"),
        "app/domain/models/document_version.py": domain_model_template("DocumentVersion", "Версия документа (для отслеживания изменений)"),
        "app/domain/models/chunk.py": domain_model_template("Chunk", "Фрагмент текста документа"),
        "app/domain/models/query.py": domain_model_template("Query", "Пользовательский поисковой запрос"),
        "app/domain/models/passage.py": domain_model_template("Passage", "Извлеченный фрагмент с контекстом (найденный чанк)"),
        "app/domain/models/answer.py": domain_model_template("Answer", "Итоговый ответ системы пользователю"),
        "app/domain/models/citation.py": domain_model_template("Citation", "Цитата/ссылка на часть документа в ответе"),
        "app/domain/models/tool_request.py": domain_model_template("ToolRequest", "Запрос на вызов инструмента со стороны LLM/Агента"),
        "app/domain/models/tool_result.py": domain_model_template("ToolResult", "Результат выполнения инструмента"),
        "app/domain/models/audit_record.py": domain_model_template("AuditRecord", "Запись журнала аудита"),
        "app/domain/models/evaluation_result.py": domain_model_template("EvaluationResult", "Результат оценки качества (метрика)"),
        
        # Domain Ports
        "app/domain/ports/__init__.py": INIT_TEMPLATE,
        "app/domain/ports/llm_port.py": port_template("LlmPort", "Интерфейс для взаимодействия с языковыми моделями"),
        "app/domain/ports/embeddings_port.py": port_template("EmbeddingsPort", "Интерфейс для генерации эмбеддингов"),
        "app/domain/ports/vector_store_port.py": port_template("VectorStorePort", "Интерфейс векторной базы данных"),
        "app/domain/ports/metadata_repo_port.py": port_template("MetadataRepoPort", "Интерфейс репозитория метаданных в РСУБД (PostgreSQL)"),
        "app/domain/ports/blob_store_port.py": port_template("BlobStorePort", "Интерфейс для хранения сырых файлов (S3, GCS)"),
        "app/domain/ports/queue_port.py": port_template("QueuePort", "Интерфейс очереди сообщений для асинхронных задач"),
        "app/domain/ports/trace_port.py": port_template("TracePort", "Интерфейс для систем мониторинга/трассировки (Observability)"),
        
        # Infra Adapters
        "app/infra/__init__.py": INIT_TEMPLATE,
        "app/infra/llm/__init__.py": INIT_TEMPLATE,
        "app/infra/llm/gemini_adapter.py": infra_adapter_template("GeminiAdapter", "Адаптер для модели Google Gemini", "LlmPort"),
        "app/infra/embeddings/__init__.py": INIT_TEMPLATE,
        "app/infra/embeddings/vertex_embeddings_adapter.py": infra_adapter_template("VertexEmbeddingsAdapter", "Адаптер эмбеддингов Google Vertex AI", "EmbeddingsPort"),
        "app/infra/vectorstore/__init__.py": INIT_TEMPLATE,
        "app/infra/vectorstore/vertex_vector_search_adapter.py": infra_adapter_template("VertexVectorSearchAdapter", "Векторный поиск Vertex AI", "VectorStorePort"),
        "app/infra/vectorstore/chroma_adapter.py": infra_adapter_template("ChromaAdapter", "Векторная база данных ChromaDB (локальная/тестовая)", "VectorStorePort"),
        "app/infra/storage/__init__.py": INIT_TEMPLATE,
        "app/infra/storage/gcs_blob_adapter.py": infra_adapter_template("GcsBlobAdapter", "Хранилище объектов в Google Cloud Storage", "BlobStorePort"),
        "app/infra/storage/postgres_metadata_adapter.py": infra_adapter_template("PostgresMetadataAdapter", "Репозиторий метаданных в PostgreSQL", "MetadataRepoPort"),
        "app/infra/queue/__init__.py": INIT_TEMPLATE,
        "app/infra/queue/pubsub_adapter.py": infra_adapter_template("PubSubAdapter", "Очередь сообщений через Google Cloud Pub/Sub", "QueuePort"),
        "app/infra/observability/__init__.py": INIT_TEMPLATE,
        "app/infra/observability/trace_adapter.py": infra_adapter_template("TraceAdapter", "Трассировка запросов через OpenTelemetry", "TracePort"),
        
        # Tests
        "tests/__init__.py": INIT_TEMPLATE,
        "tests/unit/__init__.py": INIT_TEMPLATE,
        "tests/unit/test_retrieval_service.py": UNIT_TEST,
        "tests/integration/__init__.py": INIT_TEMPLATE,
        "tests/contract/__init__.py": INIT_TEMPLATE,
        "tests/contract/test_health_route.py": CONTRACT_TEST,
        "tests/eval/__init__.py": INIT_TEMPLATE,
        "tests/smoke_test.py": SMOKE_TEST,
    }
    
    for rel_path, content in files.items():
        full_path = Path(root) / rel_path
        write_file(full_path, content)
        print(f"Created: {rel_path}")

if __name__ == "__main__":
    main()
