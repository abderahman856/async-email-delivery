from pydantic import BaseModel


class EmailUpdate(BaseModel):
    subject:str | None = None
    body:str | None = None
    status:str | None = None
    priority:str | None = None

    