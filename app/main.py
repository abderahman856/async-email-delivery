from fastapi import FastAPI
from app.api.routers import health
from app.api.routers import emails

app = FastAPI()

app.include_router(health.router)
app.include_router(emails.router)
