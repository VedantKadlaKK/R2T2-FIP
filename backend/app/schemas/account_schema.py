from pydantic import BaseModel, EmailStr
from datetime import datetime


class AccountCreate(BaseModel):
    account_number: str
    account_holder: str
    email: EmailStr
    balance: float = 0.0
    account_type: str = "savings"


class AccountResponse(BaseModel):
    id: int
    account_number: str
    account_holder: str
    email: str
    balance: float
    account_type: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True