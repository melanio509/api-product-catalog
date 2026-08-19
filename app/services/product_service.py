from app.repositories.product_repository import (
    create_product,
    list_products,
    get_product_by_id,
    list_products_by_stock,
    list_products_by_category,
    list_products_by_feature,
    update_stock,
    change_product_name,
    delete_product
)

from app.core.exceptions import (
    ProductNotFoundError,
    InsufficientStockError
)


def product_json(product: dict) -> dict:
    return {
        "id": str(product["_id"]),
        "name": product["name"],
        "price": product["price"],
        "category": product["category"],
        "stock": product["stock"],
        "features": product.get("features", {}),
        "active": product.get("active", True)
    }


def product_create_new(product: dict) -> str:
    product["active"] = True

    return create_product(product)


def products_get_all():
    products = list_products()

    return [
        product_json(product)
        for product in products
    ]


def products_get_with_minimum_stock(minimum: int):
    products = list_products_by_stock(minimum)

    return [
        product_json(product)
        for product in products
    ]


def products_get_by_category(category: str):
    products = list_products_by_category(category)

    return [
        product_json(product)
        for product in products
    ]


def product_update_stock(prod_id: str, quantity: int):
    product = update_stock(prod_id, quantity)

    if product is not None:
        return {
            "id": str(product["_id"]),
            "name": product["name"],
            "stock": product["stock"]
        }

    product_exists = get_product_by_id(prod_id)

    if product_exists is None:
        raise ProductNotFoundError()

    raise InsufficientStockError()


def products_get_with_feature(
    name: str,
    value: str | None = None
):
    products = list_products_by_feature(name, value)

    return [
        product_json(product)
        for product in products
    ]


def product_update_name(prod_id: str, name: str):
    product = change_product_name(prod_id,name)

    if product is None:
        raise ProductNotFoundError()

    return product_json(product)


def product_delete(prod_id: str):
    product = delete_product(prod_id)

    if product is None:
        raise ProductNotFoundError()

    return {
        "message": "Produto eliminado com sucesso.",
        "id": str(product["_id"])
    }
