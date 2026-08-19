from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    ProductNotFoundError,
    InsufficientStockError
)

from app.core.database import database
from app.routes.products import router as products_router

app = FastAPI(
    title="API - Catálogo de Produtos e gestão de Stock",
    description="API REST para gestão de produtos e stock de uma loja online",
    version="1.0.0"
)


@app.exception_handler(ProductNotFoundError)
async def product_not_found_handler(
    request: Request,
    exc: ProductNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": "Produto não encontrado."
        }
    )


@app.exception_handler(InsufficientStockError)
async def insufficient_stock_handler(
    request: Request,
    exc: InsufficientStockError
):
    return JSONResponse(
        status_code=400,
        content={
            "detail": "Stock insuficiente para realizar a operação."
        }
    )


app.include_router(products_router)

@app.get("/")
def root():
    return {
        "message": "API do Catálogo de Produtos",
        "status": "online"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.get("/health/database")
def database_health():
    try:
        database.command("ping")

        return {
            "status": "ok",
            "database": "MongoDB",
            "connection": "established"
        }

    except Exception as e:
        return {
            "status": "error",
            "database": "MongoDB",
            "connection": "failed",
            "error": str(e)
        }
