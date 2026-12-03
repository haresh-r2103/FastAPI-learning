
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# Models

class ItemCreate(BaseModel):
    name: str
    price: float
    description: Optional[str] = None


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    description: Optional[str] = None


class ItemResponse(BaseModel):
    id: int
    name: str
    price: float
    description: Optional[str] = None


# In-memory database
db_users: dict[int, dict] = {}
c = 0


# CREATE
@app.post("/items", status_code=201)
def create_item(item: ItemCreate) -> ItemResponse:
    global c
    c += 1

    new_item = item.model_dump()
    new_item["id"] = c

    db_users[c] = new_item

    return ItemResponse(**new_item)


# READ ALL
@app.get("/items")
def list_items(skip: int = 0, limit: int = 10) -> list[ItemResponse]:
    all_items = list(db_users.values())

    return [
        ItemResponse(**item)
        for item in all_items[skip:skip + limit]
    ]


# READ ONE
@app.get("/items/{item_id}")
def get_item(item_id: int) -> ItemResponse:
    if item_id not in db_users:
        raise HTTPException(status_code=404, detail="Item not found")

    return ItemResponse(**db_users[item_id])


# UPDATE
@app.put("/items/{item_id}")
def update_item(item_id: int, item: ItemUpdate) -> ItemResponse:

    if item_id not in db_users:
        raise HTTPException(status_code=404, detail="Item not found")

    stored = db_users[item_id]

    update_data = item.model_dump(exclude_unset=True)

    stored.update(update_data)

    return ItemResponse(**stored)


# DELETE
@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):

    if item_id not in db_users:
        raise HTTPException(status_code=404, detail="Item not found")

    del db_users[item_id]



# Search By filter 

@app.get("/items", status_code=201)
def search_items(
    name: str | None = None
) -> list[ItemResponse]:
    
    res = []

    for item in db_users.values():
        if name is None or name.lower in item["name"].lower():
            res.append(item)
    return res

        
        
        