from typing import Any

from pydantic import BaseModel, Field, StrictInt, field_validator


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    category: str = Field(..., min_length=1)
    stock: StrictInt = Field(..., ge=0)
    features: dict[str, Any] = Field(default_factory=dict)

    @field_validator("name", "category")
    @classmethod
    def validate_text(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Este campo não pode estar vazio.")

        return value

class ProductUpdate(BaseModel):
    name: str = Field(..., min_length=1)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("O nome não pode estar vazio.")

        return value

class StockUpdate(BaseModel):
    quantity: StrictInt

class ProductResponse(BaseModel):
    id: str
    name: str
    price: float
    category: str
    stock: int
    features: dict[str, Any]
    active: bool
