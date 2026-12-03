from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


app = FastAPI()

# @app.get("/")
# async def home()
#     return {"message": "Hello World!"}



# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     return {"user_id": user_id}



# @app.get("/companies/{company_id}/employees/{emp_id}")
# def get_details(company_id: int, emp_id: int):
#     return {
#         "Company_id": company_id,
#         "emp_id": emp_id
#     }



# @app.get("/products")

# def list_products(category: str = None, min_price: float = 0, limit: int = 10):
#     return {
#         "category": category,
#         "min_price": min_price,
#         "limit": limit
#     }


@app.get("/users/{user_id}/orders")
def get_user_order(
    user_id: int,
    status: str = None,
    page: int = 1,
    per_page: int = 20
):
    return {
        "user_id": user_id,
        "status": status,
        "page": page,
        "per_page": per_page
    }

