from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    ForeignKey,
    DateTime
)

from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    transaction_id = Column(String, unique=True, nullable=False)

    account_id = Column(
        Integer,
        ForeignKey("accounts.id")
    )

    amount = Column(Float, nullable=False)

    merchant = Column(String, nullable=False)

    transaction_type = Column(String)

    location = Column(String)

    device_id = Column(String)

    ip_address = Column(String)

    currency = Column(String, default="INR")

    status = Column(String, default="success")

    risk_score = Column(Float, default=0.0)

    is_fraudulent = Column(Boolean, default=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    account = relationship(
        "Account",
        back_populates="transactions"
    )