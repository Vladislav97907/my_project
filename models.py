from pydantic import BaseModel
from enum import StrEnum
from sqlalchemy.orm import Mapped, mapped_column
from my_project.db import Base

class UserRole(StrEnum):
    USER = "user"
    ADMIN = "admin"


class User(BaseModel):
    id: Mapped[int]
    login: Mapped[str]
    name: Mapped[str]
    email: Mapped[str]
    password: Mapped[str]
    role: Mapped[UserRole]
    
class Pet(BaseModel):
    id: Mapped[int]
    name: Mapped[str]