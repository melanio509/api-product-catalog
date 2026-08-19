import os

from pymongo import MongoClient
from app.core.config import settings


MONGODB_URL = os.getenv("MONGODB_URL")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE")
MONGODB_USERNAME = os.getenv("MONGODB_USERNAME")
MONGODB_PASSWORD = os.getenv("MONGODB_PASSWORD")
MONGODB_AUTH_SOURCE = os.getenv("MONGODB_AUTH_SOURCE", "admin")

client = MongoClient(
    settings.mongodb_url,
    username=settings.mongodb_username,
    password=settings.mongodb_password,
    authSource=settings.mongodb_auth_source
)

database = client[settings.mongodb_database]

products_collection = database["produtos"]
