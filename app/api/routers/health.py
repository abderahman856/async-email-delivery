from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "The application is healthy"}