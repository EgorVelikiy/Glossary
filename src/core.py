from fastapi import FastAPI

from src.routers import root_router, terms_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Глоссарий React State Management",
        description=(
            "API для управления терминами глоссария инструментов управления состоянием в React-приложениях"
        ),
        version="1.0.0",
    )

    app.include_router(root_router)
    app.include_router(terms_router)

    return app


