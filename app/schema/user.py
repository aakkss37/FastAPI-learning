from pydantic import BaseModel


class Blog (BaseModel):
    title: str
    body: str
    
class BlogResponse(Blog):
    id : int
    class Config:
        orm_mode = True
        
        
        
class User(BaseModel):
    name: str
    email: str
    
class UserResponse(User):
    id: int
    
    class Config:
        orm_mode = True
        
