import time

from sqlalchemy.orm import Session

from app.models.transaction import Transaction

from app.core.logger import fraud_logger


def background_fraud_check(
    transaction_id: int,
    db: Session
):

    # Simulate heavy fraud analysis
    time.sleep(5)

    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if not transaction:
        return

    # Advanced fraud logic
    advanced_risk = transaction.risk_score

    if transaction.amount > 120000:
        advanced_risk += 25

    if transaction.merchant == "CryptoExchange":
        advanced_risk += 30

    if transaction.location == "Offshore":
        advanced_risk += 40

    transaction.risk_score = advanced_risk

    if advanced_risk >= 70:

        transaction.is_fraudulent = True

        fraud_logger.warning(
            f"ASYNC FRAUD ALERT | "
            f"TXN_ID={transaction.transaction_id} | "
            f"UPDATED_RISK={advanced_risk}"
        )

    db.commit()