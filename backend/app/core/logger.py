import logging


# Main Application Logger
app_logger = logging.getLogger("app_logger")
app_logger.setLevel(logging.INFO)

app_handler = logging.FileHandler("logs/app.log")

app_formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

app_handler.setFormatter(app_formatter)

app_logger.addHandler(app_handler)


# Fraud Logger
fraud_logger = logging.getLogger("fraud_logger")
fraud_logger.setLevel(logging.WARNING)

fraud_handler = logging.FileHandler("logs/fraud.log")

fraud_formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

fraud_handler.setFormatter(fraud_formatter)

fraud_logger.addHandler(fraud_handler)


# Transaction Logger
transaction_logger = logging.getLogger(
    "transaction_logger"
)

transaction_logger.setLevel(logging.INFO)

transaction_handler = logging.FileHandler(
    "logs/transactions.log"
)

transaction_formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

transaction_handler.setFormatter(
    transaction_formatter
)

transaction_logger.addHandler(
    transaction_handler
)