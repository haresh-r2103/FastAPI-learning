# from fastapi import FastAPI
# from pydantic import BaseModel


# class Item(BaseModel):
#     name: str
#     description: str | None = None
#     price: float
#     tax: float | None = None


# app = FastAPI()


# @app.post("/items/")
# async def create_item(item: Item):
#     return item

# from fastapi import FastAPI
# from pydantic import BaseModel, EmailStr
# from typing import Optional



# app = FastAPI()

# users_db: dict[int, dict] = {}
# curr_id = 0

# class UserCreate(BaseModel):
#     name: str
#     email: EmailStr
#     age: Optional[int] = None

# class UserResponse(BaseModel):
#     id: int
#     name: str
#     email: EmailStr
#     age: Optional[int] = None




# # In-memory storage (we'll replace with a DB later)
# users_db: dict[int, dict] = {}
# current_id = 0


# class UserCreate(BaseModel):
#     name: str
#     email: EmailStr
#     age: Optional[int] = None


# class UserResponse(BaseModel):
#     id: int
#     name: str
#     email: EmailStr
#     age: Optional[int] = None


# @app.post("/users", status_code=201)
# def create_user(user: UserCreate) -> UserResponse:
#     global current_id
#     current_id += 1

#     user_data = user.model_dump()
#     user_data["id"] = current_id
#     users_db[current_id] = user_data

#     return UserResponse(**user_data)




from fastapi import FastAPI
from pydantic import BaseModel, Field

# class Product(BaseModel):
#     name: str = Field(min_length=3, max_length=50)
#     price: float = Field(ge=0)
#     quantity: int = Field(gt=1)
#     description: str | None = None



# app = FastAPI()


# @app.post("/products", status_code=201)
# async def create_product(product: Product):
#     return {
#         "message": "Product created successfully",
#         "product": product
#     }
    


# RESPONSE MODEL



class Product(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    price: float = Field(ge=0)
    quantity: int = Field(gt=1)
    description: str | None = None

class productResponse(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    price: float = Field(ge=0)
    quantity: int = Field(gt=1)


class ProductResponseModel(BaseModel):
    message: str
    product: productResponse
    




app = FastAPI()

@app.post("/products", response_model=ProductResponseModel, status_code=201)
def create_product_response(product: Product):
    return {
        "message": "Product created successfully",
        "product": ProductResponseModel
    }