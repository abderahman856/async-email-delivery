from fastapi import FastAPI
from app.api.routers import emails, health

app = FastAPI()

app.include_router(emails.router)
app.include_router(health.router)