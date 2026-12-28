from pydantic import BaseModel, EmailStr, Field
from typing import Literal

class EmailRequest(BaseModel):
    sender: EmailStr
    recipient: EmailStr
    subject: str=Field(min_length=10, max_length=150)
    body: str=Field(min_length=10, max_length=150)
    priority: Literal["low", "high", "medium"]


    