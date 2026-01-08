from typing import Union

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    user_id: int
    name: str
    surname: str
    email: str

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


@app.get("/users/{user_id}")
async def get_user(user_id: int, limit: Union[int, None] = None):
    return {"item_id": user_id, "pagination": {"limit": limit}}

@app.post("/users")
async def create_user(user: User):
    return user
