from typing import Literal
from fastapi import APIRouter, Response, status
from pydantic import BaseModel, EmailStr, Field, field_validator

router = APIRouter(prefix="/emails", tags=["emails"])

class EmailRequest(BaseModel):
    sender: EmailStr
    recipient: EmailStr
    subject: str = Field(min_length=1, max_length=150)
    body: str = Field(min_length=10)
    priority: Literal["low", "medium", "high"]

    @field_validator("subject", "body")
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("This fields cannot contain any spaces")

        return value


class EmailUpdate(BaseModel):
    subject: str = Field(min_length=1, max_length=150)


    


@router.post("/emails", status_code=status.HTTP_201_CREATED)
def create_email(email: EmailRequest):
    return {
        "message": "Email created successfully",
        "email": email,
    }
 


@router.get("/emails", status_code=status.HTTP_200_OK)
def get_emails():
    return {
        "message": "You retrieved the emails successfully",
    }



@router.get("/emails/{email_id}", status_code=status.HTTP_200_OK)
def specific_email(email_id):
    return {
        "message" : "you get back your email",
        "email_id" : email_id
    }



@router.delete("/emails/{email_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_email( email_id: int):
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.patch("/emails/{email_id}", status_code=status.HTTP_200_OK)
def update_email(email_id: int, email: EmailUpdate):
    return {
        "message": "You updated your email",
        "email_id": email_id,
        "updated_data": email
    }


