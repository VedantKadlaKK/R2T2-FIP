import random
import requests
import time

from faker import Faker

fake = Faker()

BASE_URL = "http://127.0.0.1:8000"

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


def create_account(index):

    payload = {
        "account_number": f"ACC{random.randint(100000, 999999)}",
        "account_holder": fake.name(),
        "email": fake.email(),
        "balance": random.randint(50000, 300000),
        "account_type": "savings"
    }

    response = requests.post(
        f"{BASE_URL}/accounts/",
        json=payload
    )

    try:
        return response.json()

    except Exception:
        print("Account Creation Failed")
        print(response.text)

        return None


def create_transaction(account_id, index):

    amount = random.randint(1000, 150000)

    location = random.choice(LOCATIONS)

    payload = {
        "transaction_id": f"TXN{random.randint(1000000, 9999999)}",
        "account_id": account_id,
        "amount": amount,
        "merchant": random.choice(MERCHANTS),
        "transaction_type": random.choice(
            ["credit", "debit"]
        ),
        "location": location,
        "device_id": fake.uuid4(),
        "ip_address": fake.ipv4()
    }

    response = requests.post(
        f"{BASE_URL}/transactions/",
        json=payload
    )

    print(response.json())


def main():

    created_accounts = []

    print("\nCreating Accounts...\n")

    for i in range(10):

        account = create_account(i)

        if account:

            created_accounts.append(account)

            print(
                f"Created Account: "
                f"{account['account_number']}"
            )

    print("\nGenerating Transactions...\n")

    transaction_index = 1

    for _ in range(100):

        random_account = random.choice(created_accounts)

        create_transaction(
            random_account["id"],
            transaction_index
        )

        transaction_index += 1

        time.sleep(0.2)


if __name__ == "__main__":
    main()