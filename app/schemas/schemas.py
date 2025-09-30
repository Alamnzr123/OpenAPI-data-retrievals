from pydantic import BaseModel, Field
from typing import List, Optional, Any

class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: int

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        orm_mode = True

class BodyRecordSchema(BaseModel):
    title: str
    author: str
    publish_date: Optional[str]
    status: str
    error_reason: Optional[str]

class PayloadResponseSchema(BaseModel):
    status: str
    error_reason: Optional[str]
    body_records: List[BodyRecordSchema]

class BodyError(BaseModel):
    line_number: int
    raw_data: Optional[str]
    reason: str

class FileProcessErrorResponse(BaseModel):
    status: str
    reason: str
    processed_body_count: int = 0
    body_with_issues: int = 0
    issues: Optional[List[BodyError]]

class FileProcessResponse(BaseModel):
    status: str
    processed_body_count: int
    body_with_issues: int = 0
    issues: Optional[List[BodyError]]

class BookModel(BaseModel):
    id: int
    book_title: str
    author: str
    publish_date: str

class PaginatedBooksResponse(BaseModel):
    total: int
    skip: int
    limit: int
    items: List[BookModel]