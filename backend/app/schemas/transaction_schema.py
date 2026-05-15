from pydantic import BaseModel
from datetime import datetime


class TransactionCreate(BaseModel):
    transaction_id: str
    account_id: int
    amount: float
    merchant: str
    transaction_type: str
    location: str
    device_id: str
    ip_address: str


class TransactionResponse(BaseModel):
    id: int
    transaction_id: str
    account_id: int
    amount: float
    merchant: str
    transaction_type: str
    location: str
    device_id: str
    ip_address: str
    currency: str
    status: str
    risk_score: float
    is_fraudulent: bool
    created_at: datetime

    class Config:
        from_attributes = True