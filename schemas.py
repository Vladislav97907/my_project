from pydantic import BaseModel, EmailStr, StringConstraints
from typing import Annotated
from starlette.convertors import StringConvertor


class StatusResponse(BaseModel):
    status: str


class emailResponse(BaseModel):
    email: str


class User(BaseModel):
    login: Annotated[str, StringConstraints(min_length=1)]
    name: Annotated[str, StringConstraints(min_length=1)]
    email: EmailStr
    password: Annotated[str, StringConstraints(min_length=6, max_length=32)]


class UserResponse(BaseModel):
    name: str
    email: str


class PetCreate(BaseModel):
    name: str
    

class petResponse(BaseModel):
    id: int
    name: str
    
    
class USerRole(str):
    ADMIN = "admin"
    USER = "user"