from pydantic import BaseModel, EmailStr, conint
from typing import Optional, List
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    is_admin: bool
    created_at: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'

class ProductCreate(BaseModel):
    title: str
    description: Optional[str]
    price: float
    stock: int = 0

class ProductOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    price: float
    stock: int
    created_at: datetime

    class Config:
        orm_mode = True

class ReviewCreate(BaseModel):
    rating: conint(ge=1, le=5)
    comment: Optional[str]

class ReviewOut(BaseModel):
    id: int
    user_id: int
    product_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True

class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = 1

class OrderCreate(BaseModel):
    shipping_address: Optional[str]
    coupon_code: Optional[str]

class OrderOut(BaseModel):
    id: int
    user_id: int
    total: float
    status: str
    created_at: datetime

    class Config:
        orm_mode = True
