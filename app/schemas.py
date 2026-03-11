from pydantic import BaseModel, EmailStr


class CreateLead(BaseModel):
    first_name: str
    last_name:str
    email: EmailStr
    phone: int
    source: str

