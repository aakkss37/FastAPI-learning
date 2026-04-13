# import uvicorn
from fastapi import FastAPI, status, Response, HTTPException
from typing import Optional
from pydantic import BaseModel
from sqlmodel import select

from app.db.db import create_db_and_tables
from app.models.blog import Blog, BlogBase
from app.db.db import SessionDep


app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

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


@app.post("/blog", status_code=status.HTTP_201_CREATED )
def create_blog(req_body: BlogBase, session: SessionDep):
    new_blog = Blog(title=req_body.title, body=req_body.body)
    session.add(new_blog)
    session.commit()
    session.refresh(new_blog)
    return {"message": "Blog created successfully!", "blog": new_blog}

@app.patch("/blog/{blog_id}", status_code=status.HTTP_202_ACCEPTED)
def updated_blog(blog_id: int, req_body: BlogBase, session: SessionDep, res: Response):
    blog = session.get(Blog, blog_id)
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog {blog_id} not found!")
    blog.title = req_body.title
    blog.body = req_body.body
    session.add(blog)
    session.commit()
    session.refresh(blog)
    return {"message": "Blog updated successfully!", "blog": blog}

@app.get("/blog")
def get_blogs(session: SessionDep, limit: int = 10, offset: int = 0):
    blog = session.exec(select(Blog).limit(limit).offset(offset)).all()
    return {"message": "Blogs retrieved successfully!", "blog": blog}

@app.get("/blog/{blog_id}")
def get_blog(blog_id: int, session: SessionDep, res: Response):
    blog = session.get(Blog, blog_id)
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog {blog_id} not found!")
    return {"message": "Blog retrieved successfully!", "blog": blog}

@app.delete("/blog/{blog_id}")
def delete_blog(blog_id: int, session: SessionDep, res: Response):
    blog = session.get(Blog, blog_id)
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog {blog_id} not found!")
    session.delete(blog)
    session.commit()
    return {"message": "Blog deleted successfully!"}







# @app.post("/user", )



# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=9000)