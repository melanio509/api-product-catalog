from fastapi import APIRouter, status

from app.schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate,
    StockUpdate
)

from app.services.product_service import (
    product_create_new,
    products_get_all,
    products_get_with_minimum_stock,
    products_get_by_category,
    products_get_with_feature,
    product_update_stock,
    product_update_name,
    product_delete
)


router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"]
)


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(product: ProductCreate):
    product_data = product.model_dump()

    product_id = product_create_new(product_data)

    return {
        **product_data,
        "id": product_id,
        "active": True
    }


@router.get("")
def list_products():
    return products_get_all()


@router.get("/stock")
def list_products_with_minimum_stock(minimo: int):
    return products_get_with_minimum_stock(minimo)


@router.get("/categoria/{category}")
def list_products_by_category(category: str):
    return products_get_by_category(category)


@router.get("/caracteristicas")
def list_products_with_feature(
    name: str,
    value: str | None = None
):
    return products_get_with_feature(name, value)


@router.patch("/{product_id}/stock")
def update_stock(
    product_id: str,
    stock_update: StockUpdate
):
    return product_update_stock(
        product_id,
        stock_update.quantity
    )


@router.patch("/{product_id}")
def update_product_name(
    product_id: str,
    product: ProductUpdate
):
    return product_update_name(
        product_id,
        product.name
    )


@router.delete("/{product_id}")
def delete_product(product_id: str):
    return product_delete(product_id)
