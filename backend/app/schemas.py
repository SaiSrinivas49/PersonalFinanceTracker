from pydantic import BaseModel, EmailStr
from datetime import date
from typing import List, Optional

# Expense Schemas
class ExpenseBase(BaseModel):
    title: str
    amount: float
    date: date
    category: Optional[str] = None

class ExpenseCreate(ExpenseBase):
    pass

class Expense(ExpenseBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True

# User Schemas
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool = True
    expenses: List[Expense] = []

    class Config:
        orm_mode = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None