def calculate_risk_score(amount: float, location: str):
    risk_score = 0.0

    # High-value transaction
    if amount > 100000:
        risk_score += 40

    # Medium-value transaction
    elif amount > 50000:
        risk_score += 20

    # Suspicious locations
    suspicious_locations = [
        "Unknown",
        "Dark Web",
        "Offshore"
    ]

    if location in suspicious_locations:
        risk_score += 50

    # Fraud threshold
    is_fraudulent = risk_score >= 50

    return {
        "risk_score": risk_score,
        "is_fraudulent": is_fraudulent
    }