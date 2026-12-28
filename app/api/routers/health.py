from fastapi import FastAPI, APIRouter

router = APIRouter()

@router.get("/health")
def check_health():
    return {"message": "The application is running successfully"}

