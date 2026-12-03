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

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from typing import Optional



app = FastAPI()

users_db: dict[int, dict] = {}
curr_id = 0

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: Optional[int] = None

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: Optional[int] = None




# In-memory storage (we'll replace with a DB later)
users_db: dict[int, dict] = {}
current_id = 0


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: Optional[int] = None


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: Optional[int] = None


@app.post("/users", status_code=201)
def create_user(user: UserCreate) -> UserResponse:
    global current_id
    current_id += 1

    user_data = user.model_dump()
    user_data["id"] = current_id
    users_db[current_id] = user_data

    return UserResponse(**user_data)


