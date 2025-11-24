import asyncio
import sys

from fastapi.responses import HTMLResponse
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dishka.integrations.fastapi import setup_dishka
from dishka import AsyncContainer
import uvicorn

from src.middlewares import exception_middleware, transaction_middleware
from src.exceptions import register_exception_handlers
from src.ioc.ioc_main import create_container
from src.config import Config, create_config
from src.infrastructure.adapters.controllers import (
    health_controller,
    document_controller,
    question_controller,
    static_controller
)
from src.logger import logger


def setup_routers(app: FastAPI) -> None:
    app.include_router(health_controller.router, tags=["Health"])
    app.include_router(document_controller.router, tags=["Document"])
    app.include_router(question_controller.router, tags=["Question"])
    app.include_router(static_controller.router, tags=["HomePage"])


def setup_middlewares(app: FastAPI, config: Config) -> None:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.cors.get_allow_origins,
        allow_methods=config.cors.get_allow_methods,
        allow_headers=config.cors.get_allow_headers,
        allow_credentials=config.cors.get_allow_credentials,
    )

    app.middleware("http")(transaction_middleware.transaction_middleware) # 1-й - оборачивает в транзакцию
    app.middleware("http")(exception_middleware.exception_middleware) # затем 2-й - перехватывает все ошибки


def setup_static_files(app: FastAPI) -> None:
    """Настройка обслуживания статических файлов"""
    app.mount("/static", StaticFiles(directory="static"), name="static")


def create_application() -> FastAPI:
    config: Config = create_config()
    app: FastAPI = FastAPI(
        root_path="/api",
        debug=True if config.app.environment == "development" else False
    )

    container: AsyncContainer = create_container()
    app.state.dishka_container = container
    setup_dishka(container, app)
    setup_middlewares(app, config)
    setup_static_files(app)
    register_exception_handlers(app)
    setup_routers(app)

    return app


if __name__ == "__main__":
    config: Config = create_config()

    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

    uvicorn.run(create_application(), host="0.0.0.0", port=config.app.port)
