from typing import Optional
from pydantic import BaseModel, Field

class UserBase(BaseModel):
    username: str
    email: str
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: Optional[str] = Field(default=None, alias="_id")
    hashed_password: str
    is_active: bool = True

    class Config:
        allow_population_by_field_name = True

class UserUpdate(UserBase):
    username: Optional[str] = None
    email: Optional[str] = None
    full_name: Optional[str] = None
    password: Optional[str] = None
