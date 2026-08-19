from app.core.database import products_collection

PRODUCTS = [
    {
        "name": "Lenovo IdeaPad 5",
        "price": 749.99,
        "category": "Computadores",
        "stock": 8,
        "features": {
            "brand": "Lenovo",
            "memory": "16GB",
            "storage": "512GB SSD",
            "color": "grey",
            "screen": "15.6"
        },
        "active": True
    },
    {
        "name": "Camisola de Algodão",
        "price": 29.90,
        "category": "Vestuário",
        "stock": 25,
        "features": {
            "size": "M",
            "color": "blue",
            "material": "cotton",
            "brand": "Urban Style"
        },
        "active": True
    },
    {
        "name": "Rato Sem Fios Logitech",
        "price": 24.99,
        "category": "Acessórios",
        "stock": 12,
        "features": {
            "brand": "Logitech",
            "connection": "Bluetooth",
            "color": "black",
            "dpi": "1600"
        },
        "active": True
    },
    {
        "name": "Teclado Mecânico RGB",
        "price": 89.90,
        "category": "Acessórios",
        "stock": 18,
        "features": {
            "brand": "KeyTech",
            "switch": "Red",
            "connection": "USB",
            "layout": "PT",
            "backlight": "RGB"
        },
        "active": True
    },
    {
        "name": "Monitor Samsung 24",
        "price": 159.99,
        "category": "Monitores",
        "stock": 15,
        "features": {
            "brand": "Samsung",
            "size": "24",
            "resolution": "Full HD",
            "connection": "HDMI"
        },
        "active": True
    }
]


def seed_products():
    inserted = products_collection.insert_many(PRODUCTS)

    print(
        f"{len(inserted.inserted_ids)} produtos inseridos com sucesso."
    )


if __name__ == "__main__":
    seed_products()