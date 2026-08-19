from bson import ObjectId
from pymongo import ReturnDocument

from app.core.database import products_collection


def create_product(product: dict) -> str:
    result = products_collection.insert_one(product)

    return str(result.inserted_id)


def get_product_by_id(prod_id: str):
    if not ObjectId.is_valid(prod_id):
        return None

    return products_collection.find_one({
        "_id": ObjectId(prod_id),
        "active": True
    })


def list_products():
    return products_collection.find({
        "active": True
    })


def list_products_by_stock(minimum: int):
    return products_collection.find({
        "active": True,
        "stock": {"$gte": minimum}
    })


def list_products_by_category(category: str):
    return products_collection.find({
        "active": True,
        "category": category
    })


def list_products_by_feature(name: str, value: str | None = None):
    filters = {
        "active": True,
        f"features.{name}": {
            "$exists": True
        }
    }

    if value is not None:
        filters[f"features.{name}"] = value

    return products_collection.find(filters)


def update_stock(prod_id: str, quantity: int):
    if not ObjectId.is_valid(prod_id):
        return None

    result = products_collection.find_one_and_update(
        {
            "_id": ObjectId(prod_id),
            "active": True,
            "$expr": {
                "$gt": [
                    {"$add": ["$stock", quantity]},
                    0
                ]
            }
        },
        {
            "$inc": {
                "stock": quantity
            }
        },
        return_document=ReturnDocument.AFTER
    )

    return result


def change_product_name(prod_id: str, name: str):
    if not ObjectId.is_valid(prod_id):
        return None

    return products_collection.find_one_and_update(
        {
            "_id": ObjectId(prod_id),
            "active": True
        },
        {
            "$set": {
                "name": name
            }
        },
        return_document=ReturnDocument.AFTER
    )


def delete_product(prod_id: str):
    if not ObjectId.is_valid(prod_id):
        return None

    return products_collection.find_one_and_update(
        {
            "_id": ObjectId(prod_id),
            "active": True
        },
        {
            "$set": {
                "active": False
            }
        },
        return_document=ReturnDocument.AFTER
    )
