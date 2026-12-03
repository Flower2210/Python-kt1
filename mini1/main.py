from fastapi import FastAPI
from pydantic import BaseModel, field_validator

app = FastAPI(title="Продукты")


class Product(BaseModel):
    name: str
    price: float
    in_stock: bool = True

    @field_validator("price")
    @classmethod
    def price_must_be_positive(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("цена должна быть больше 0")
        return value


class ProductOut(BaseModel):
    name: str
    price: float


@app.post("/products/", response_model=ProductOut)
def create_product(item: Product):
    return item
