from pydantic import BaseModel, EmailStr


class EmailModel(BaseModel):
    sender_name: str
    sender_email: EmailStr
    receiver: EmailStr
    subject: str
    body: str
