from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = {
    1: {"name": "MacBook", "price": 100000},
    2: {"name": "iPhone", "price": 80000}
}

class Product(BaseModel):
    name: str
    price: float = Field(gt=0)



@app.get("/products", status_code=200)
async def get_products(product: Product):
    return product





@app.get("/products/{product_id}", status_code=200)
async def get_product(product_id: int):
    if product_id != 101:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {"id": products["id"],  }
