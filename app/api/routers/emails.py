from fastapi import FastAPI, APIRouter
from app.schemas.email_request_model import EmailRequest
from app.schemas.email_update_model import EmailUpdate
from app.core.connection import create_email, get_emails, update_email, delete_email


router = APIRouter()

@router.get("/emails")
def get_emails_endpoint():

    emails = get_emails()

    return {
        "message" : "You've successfully retrieved all the emails",
        "emails" : emails
    }

@router.get("/email")
def specific_email(email_id: int):
    get_email = email_id
    return {
        "message" : "You've succesfully get back the email you asked for",
        "email" : get_email
    }


@router.post("/email")
def create_email_ednpoint(email: EmailRequest):

    create_email(email)

    return {
        "message" : "You've created a new eamail",
        "email": email
    }


@router.patch("/emails/{email_id}")
def update_email_endpoint(email_id: int, email: EmailUpdate):

    updated_email = update_email(email_id, email)

    return {
        "message": "You've updated your email",
        "email": updated_email
    }



@router.delete("/emails{email_id}")
def delete_email_endpoint(email_id):

    deleted_email = delete_email(email_id)

    return {
        "Message" : "You've deleted your message",
        "email" : deleted_email
    }

