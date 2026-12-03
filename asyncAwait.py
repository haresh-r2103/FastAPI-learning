

# Async / Await Basics




# import time

# def get_user():
#     time.sleep(2)

#     return "Haresh"
   



# import asyncio

# async def get_user():
#     await asyncio.sleep(2)
#     return {"name": "Haresh"}


# print(get_user())



from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime, timezone

class BookCreate(BaseModel):
    title: str
    author: str
    isbn: str
    price: float


class BookResponse(BookCreate):
    id: int
    created_at: datetime





def create_book(book_in: BookCreate) -> BookResponse:


    return BookResponse(
        **book_in.model_dump(),
        id=1,
        created_at=datetime.now(timezone.utc)
    )

if __name__ == "__main__":
    incomind_data = BookCreate(
        title="xyz",
        author="haresh",
        isbn="laskjda",
        price=21.0
    )

    saved_book = create_book(incomind_data)
    print(saved_book.model_dump_json(indent=2))

    




# class User(BaseModel):
#     name: str
#     email: EmailStr
#     age: int = Field(gt=0, lt=150)
#     bio: Optional[str] = None


# user = User(
#     name="Ravi",
#     email="rav.123@gmail.com",
#     age=21
# )

# print(user.model_dump)


# try:
#     bad_user = User(name="Ravi", email="not-an-email", age=-5)
# except Exception as e:
#     print(e)