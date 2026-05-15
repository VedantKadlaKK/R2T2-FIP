from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base


class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)

    account_number = Column(String, unique=True, nullable=False)

    account_holder = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    balance = Column(Float, default=0.0)

    account_type = Column(String, default="savings")

    status = Column(String, default="active")

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    transactions = relationship(
        "Transaction",
        back_populates="account"
    )