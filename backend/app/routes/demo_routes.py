from fastapi import APIRouter
import threading
import random
import requests
import time

from faker import Faker
from urllib.parse import urlencode

router = APIRouter(
    prefix="/demo",
    tags=["Demo"]
)

fake = Faker()

BASE_URL = "http://127.0.0.1:8000"

USERNAME = "admin"
PASSWORD = "Admin@123"

HEADERS = {}
DEMO_RUNNING = False
MERCHANTS = [
    "Amazon",
    "Flipkart",
    "Netflix",
    "Swiggy",
    "Zomato",
    "Apple",
    "Steam",
    "CryptoExchange"
]

LOCATIONS = [
    "Mumbai",
    "Delhi",
    "Pune",
    "Bangalore",
    "Hyderabad",
    "Unknown",
    "Offshore"
]


def get_auth_token():

    login_url = f"{BASE_URL}/auth/login"

    payload = {
        "username": USERNAME,
        "password": PASSWORD
    }

    headers = {
        "Content-Type":
            "application/x-www-form-urlencoded"
    }

    response = requests.post(
        login_url,
        data=urlencode(payload),
        headers=headers
    )

    token_data = response.json()

    return token_data["access_token"]


def create_account():

    url = f"{BASE_URL}/accounts/"

    payload = {
        "account_number":
            f"ACC{random.randint(100000, 999999)}",

        "account_holder":
            fake.name(),

        "email":
            fake.email(),

        "balance":
            random.randint(50000, 300000),

        "account_type":
            "savings"
    }

    response = requests.post(
        url,
        json=payload,
        headers=HEADERS
    )

    return response.json()


def create_transaction(account_id):

    url = f"{BASE_URL}/transactions/"

    amount = random.randint(1000, 150000)

    payload = {

        "transaction_id":
            f"TXN{random.randint(1000000, 9999999)}",

        "account_id":
            account_id,

        "amount":
            amount,

        "merchant":
            random.choice(MERCHANTS),

        "transaction_type":
            random.choice(
                ["credit", "debit"]
            ),

        "location":
            random.choice(LOCATIONS),

        "device_id":
            fake.uuid4(),

        "ip_address":
            fake.ipv4()
    }

    response = requests.post(
        url,
        json=payload,
        headers=HEADERS
    )

    print(response.json())


def run_demo():

    global HEADERS
    global DEMO_RUNNING

    token = get_auth_token()

    HEADERS = {
        "Authorization":
            f"Bearer {token}"
    }

    print("\nStarting Stress Test Demo...\n")

    accounts = []

    for _ in range(20):

        try:

            account = create_account()

            accounts.append(account)

        except Exception as e:

            print(e)

    print("\nGenerating High-Speed Transactions...\n")

    total_transactions = 1000

    for index in range(total_transactions):

        if not DEMO_RUNNING:
            break

        try:

            random_account = random.choice(accounts)

            create_transaction(
                random_account["id"]
            )

            if index % 50 == 0:

                print(
                    f"Generated "
                    f"{index} transactions"
                )

            time.sleep(0.02)

        except Exception as e:

            print(e)

    DEMO_RUNNING = False

    print("\nDemo Completed Successfully\n")
@router.post("/start")
def start_demo():

    global DEMO_RUNNING

    if DEMO_RUNNING:

        return {
            "message":
                "Demo already running"
        }

    DEMO_RUNNING = True

    demo_thread = threading.Thread(
        target=run_demo,
        daemon=True
    )

    demo_thread.start()

    return {
        "message":
            "Live demo started"
    }

@router.post("/stop")
def stop_demo():

    global DEMO_RUNNING

    DEMO_RUNNING = False

    return {
        "message":
            "Demo stopped"
    }
