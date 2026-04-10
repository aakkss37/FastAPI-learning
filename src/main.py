import uvicorn
from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel


app = FastAPI()

class Item(BaseModel):
    name: str
    description: Optional[str] = None

@app.get("/")
def index():
    return {"message": "Hello, World!"}


@app.get("/items/{item_id}")
def read_item(item_id: int): 
    return {"item_id": item_id}


@app.get("/items_list/with-parameters")
def list_with_parameters(limit: int = 10, offset: int = 0, sort: Optional[str] = None):
    return {"items": ["item1", "item2", "item3"], "limit": limit, "offset": offset, "sort": sort}


@app.post("/items/")
def create_item(req_body: Item):
    return {"name": req_body.name, "description": req_body.description}


# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=9000)