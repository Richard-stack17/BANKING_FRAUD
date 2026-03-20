import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def test_transaction_analysis():
    """Test single transaction analysis"""
    transaction_data = {
        "transaction_id": "txn_001",
        "account_id": "acc_12345",
        "amount": 2500.00,
        "currency": "USD",
        "transaction_type": "debit",
        "merchant_id": "merch_001",
        "merchant_name": "Online Store",
        "merchant_category": "retail",
        "timestamp": datetime.utcnow().isoformat(),
        "country": "US",
        "ip_address": "192.168.1.1",
        "device_id": "device_001",
        "card_present": False,
        "online_transaction": True,
        "transactions_per_day": 5,
        "avg_transaction_amount": 150.00,
        "account_age_days": 180,
        "previous_fraud_count": 0
    }
    
    response = requests.post(f"{BASE_URL}/transaction/analyze", json=transaction_data)
    print("Single Transaction Analysis:")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.json()

def test_batch_analysis():
    """Test batch transaction analysis"""
    transactions = [
        {
            "transaction_id": "txn_batch_001",
            "account_id": "acc_batch_001",
            "amount": 150.00,
            "currency": "USD",
            "transaction_type": "debit",
            "timestamp": datetime.utcnow().isoformat(),
            "country": "PE",
            "online_transaction": True,
            "transactions_per_day": 3,
            "account_age_days": 365,
            "previous_fraud_count": 0
        },
        {
            "transaction_id": "txn_batch_002",
            "account_id": "acc_batch_002",
            "amount": 8000.00,
            "currency": "USD",
            "transaction_type": "transfer",
            "timestamp": datetime.utcnow().isoformat(),
            "country": "NG",
            "online_transaction": True,
            "transactions_per_day": 25,
            "account_age_days": 15,
            "previous_fraud_count": 1
        }
    ]
    
    batch_data = {"transactions": transactions}
    response = requests.post(f"{BASE_URL}/transaction/batch-analyze", json=batch_data)
    print("\nBatch Transaction Analysis:")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.json()

def test_risk_analysis():
    """Test risk analysis endpoint"""
    transaction_data = {
        "transaction_id": "txn_risk_001",
        "account_id": "acc_risk_001",
        "amount": 12000.00,
        "currency": "USD",
        "transaction_type": "transfer",
        "timestamp": datetime.utcnow().isoformat(),
        "country": "RU",
        "online_transaction": True,
        "transactions_per_day": 50,
        "account_age_days": 5,
        "previous_fraud_count": 2
    }
    
    response = requests.post(f"{BASE_URL}/risk/analyze", json=transaction_data)
    print("\nRisk Analysis:")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.json()

if __name__ == "__main__":
    print("Testing Banking Fraud Detection API")
    print("=" * 50)
    
    try:
        test_transaction_analysis()
        test_batch_analysis()
        test_risk_analysis()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API server.")
        print("Make sure the server is running on http://localhost:8000")
        print("Run: uvicorn risk_api:app --reload")
