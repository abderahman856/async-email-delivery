from pydantic import BaseModel, EmailStr, Field
from typing import Literal

class EmailResponse(BaseModel):
    id: int
    sender: EmailStr
    recipient: EmailStr
    subjet: str=Field(min_length=10, max_length=150)
    body: str=Field(min_length=10, max_length=150)
    status: Literal["pending", "sent", "devlivered", "failed"]

    