from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    BackgroundTasks
)
from sqlalchemy.orm import Session
from sqlalchemy import func


from collections import defaultdict


from app.database import get_db

from app.models.transaction import Transaction
from app.models.account import Account

from app.schemas.transaction_schema import (
    TransactionCreate,
    TransactionResponse
)

from app.services.security_service import (
    get_current_user
)

from app.services.async_fraud_monitor import (
    background_fraud_check
)

from app.core.logger import (
    transaction_logger,
    fraud_logger
)

from app.services.risk_engine import calculate_risk_score

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.post("/", response_model=TransactionResponse)
def create_transaction(
    transaction: TransactionCreate,
    background_tasks: BackgroundTasks,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Find account
    account = db.query(Account).filter(
        Account.id == transaction.account_id
    ).first()

    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    # Fraud analysis
    risk_analysis = calculate_risk_score(
        amount=transaction.amount,
        location=transaction.location
    )

    # Update balance
    if transaction.transaction_type == "debit":

        if account.balance < transaction.amount:
            raise HTTPException(
                status_code=400,
                detail="Insufficient balance"
            )

        account.balance -= transaction.amount

    elif transaction.transaction_type == "credit":
        account.balance += transaction.amount

    # Create transaction
    new_transaction = Transaction(
        transaction_id=transaction.transaction_id,
        account_id=transaction.account_id,
        amount=transaction.amount,
        merchant=transaction.merchant,
        transaction_type=transaction.transaction_type,
        location=transaction.location,
        device_id=transaction.device_id,
        ip_address=transaction.ip_address,
        risk_score=risk_analysis["risk_score"],
        is_fraudulent=risk_analysis["is_fraudulent"]
    )

    db.add(new_transaction)

    db.commit()

    db.refresh(new_transaction)
    background_tasks.add_task(
    background_fraud_check,
    new_transaction.id,
    db
)

    transaction_logger.info(
        f"Transaction Created | "
        f"TXN_ID={new_transaction.transaction_id} | "
        f"ACCOUNT_ID={new_transaction.account_id} | "
        f"AMOUNT={new_transaction.amount} | "
        f"RISK_SCORE={new_transaction.risk_score}"
    )

    if new_transaction.is_fraudulent:

        fraud_logger.warning(
            f"FRAUD DETECTED | "
            f"TXN_ID={new_transaction.transaction_id} | "
            f"ACCOUNT_ID={new_transaction.account_id} | "
            f"AMOUNT={new_transaction.amount} | "
            f"LOCATION={new_transaction.location}"
        )

    return new_transaction


@router.get("/", response_model=list[TransactionResponse])
def get_transactions(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    transactions = db.query(Transaction).all()

    return transactions


@router.get("/account/{account_id}")
def get_account_transactions(
    account_id: int,
    db: Session = Depends(get_db)
):

    transactions = db.query(Transaction).filter(
        Transaction.account_id == account_id
    ).all()

    return {
        "account_id": account_id,
        "total_transactions": len(transactions),
        "transactions": transactions
    }

@router.get("/fraudulent")
def get_fraudulent_transactions(
    db: Session = Depends(get_db)
):

    fraudulent_transactions = db.query(Transaction).filter(
        Transaction.is_fraudulent == True
    ).all()

    return {
        "fraudulent_count": len(fraudulent_transactions),
        "transactions": fraudulent_transactions
    }

@router.get("/analytics/summary")
def get_transaction_summary(
    db: Session = Depends(get_db)
):

    total_transactions = db.query(Transaction).count()

    total_volume = db.query(
        func.sum(Transaction.amount)
    ).scalar()

    fraudulent_count = db.query(Transaction).filter(
        Transaction.is_fraudulent == True
    ).count()

    avg_transaction = db.query(
        func.avg(Transaction.amount)
    ).scalar()

    return {
        "total_transactions": total_transactions,
        "total_transaction_volume": total_volume or 0,
        "fraudulent_transactions": fraudulent_count,
        "average_transaction_amount": avg_transaction or 0
    }

@router.get("/analytics/risk-distribution")
def get_risk_distribution(
    db: Session = Depends(get_db)
):

    transactions = db.query(Transaction).all()

    low_risk = 0
    medium_risk = 0
    high_risk = 0

    merchant_risk = defaultdict(int)

    location_fraud = defaultdict(int)

    for txn in transactions:

        if txn.risk_score < 30:
            low_risk += 1

        elif txn.risk_score < 70:
            medium_risk += 1

        else:
            high_risk += 1

        merchant_risk[txn.merchant] += txn.risk_score

        if txn.is_fraudulent:
            location_fraud[txn.location] += 1

    top_merchants = sorted(
        merchant_risk.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    return {

        "risk_distribution": {
            "low_risk": low_risk,
            "medium_risk": medium_risk,
            "high_risk": high_risk
        },

        "top_risky_merchants": top_merchants,

        "fraud_by_location": location_fraud
    }


from app.services.security_service import (
    require_admin
)


@router.get("/admin/fraud-review")
def admin_fraud_review(
    current_user = Depends(require_admin),
    db: Session = Depends(get_db)
):

    fraud_transactions = db.query(
        Transaction
    ).filter(
        Transaction.is_fraudulent == True
    ).all()

    return {
        "reviewed_by": current_user.username,
        "fraud_cases": fraud_transactions
    }