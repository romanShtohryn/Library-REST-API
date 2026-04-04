from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional
import enum

class BookStatus(str, enum.Enum):
    available = "available"
    issued = "issued"

class BookBase(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    description: Optional[str] = None
    status: BookStatus = BookStatus.available
    year: int = Field(..., ge=0)

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: UUID