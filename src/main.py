from contextlib import asynccontextmanager
from fastapi import FastAPI
from routes import base, data,nlp
from motor.motor_asyncio import AsyncIOMotorClient
from helpers.config import get_settings
from stores.llm.LLMProviderFactory import LLMProviderFactory
from stores.llm.vectordb.VectorDBProviderFactory import VectorDBProviderFactory
from stores.llm.templates.template_parser import TemplateParser


async def startup_span():
    settings = get_settings()
    app.mongo_conn = AsyncIOMotorClient(settings.MONGODB_URL)
    app.db_client = app.mongo_conn[settings.MONGODB_DATABASE]

    llm_provider_factory = LLMProviderFactory(config=settings)
    vectordb_provider_factory = VectorDBProviderFactory(settings)

    app.generation_client = llm_provider_factory.create(
        provider=settings.GENERATION_BACKEND
    )
    if app.generation_client and settings.GENERATION_MODEL_ID:
        app.generation_client.set_generation_model(
            model_id=settings.GENERATION_MODEL_ID
        )

    app.embedding_client = llm_provider_factory.create(
        provider=settings.EMBEDDING_BACKEND
    )
    if app.embedding_client and settings.EMBEDDING_MODEL_ID:
        app.embedding_client.set_embedding_model(
            model_id=settings.EMBEDDING_MODEL_ID,
            embedding_size=settings.EMBEDDING_MODEL_SIZE,
        )

    app.vectordb_client = vectordb_provider_factory.create(
        provider=settings.VECTOR_DB_BACKEND
    )
    if app.vectordb_client:
        app.vectordb_client.connect()

    app.template_parser = TemplateParser(
        language=settings.PRIMARY_LANG,
        default_language=settings.DEFAULT_LANG
    )


async def shutdown_span():
    app.mongo_conn.close()
    if getattr(app, "vectordb_client", None):
        app.vectordb_client.disconnect()


@asynccontextmanager
async def lifespan(fastapi_app: FastAPI):
    await startup_span()
    try:
        yield
    finally:
        await shutdown_span()


app = FastAPI(lifespan=lifespan)

app.include_router(base.base_router)
app.include_router(data.data_router)
app.include_router(nlp.nlp_router)
