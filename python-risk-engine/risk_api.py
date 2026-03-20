from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import random
import time
from datetime import datetime
from typing import List, Dict
import uuid

from ml_service import predict_fraud
from schemas import (
    TransactionRequest, 
    TransactionResponse, 
    BatchTransactionRequest,
    BatchTransactionResponse,
    RiskAnalysis,
    TransactionType,
    TransactionStatus,
    MerchantCategory
)

class SimplePredictRequest(BaseModel):
    amount: float = Field(..., gt=0)
    transactions_per_day: int = Field(default=1, ge=0)

app = FastAPI(
    title="Banking Fraud Detection API",
    description="Advanced fraud detection system with ML-powered risk assessment",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict")
def simple_predict(req: SimplePredictRequest):
    """Lightweight prediction endpoint for the dashboard frontend."""
    try:
        ml_fraud = predict_fraud(req.amount, req.transactions_per_day)

        # Simple risk score calculation
        risk_score = 0
        if req.amount > 1000:
            risk_score += min(40, int(req.amount / 100))
        if req.transactions_per_day > 20:
            risk_score += 25
        elif req.transactions_per_day > 10:
            risk_score += 15
        risk_score += random.randint(0, 20)
        risk_score = min(100, risk_score)

        fraud_flag = risk_score > 70 or ml_fraud

        return {
            "risk_score": risk_score,
            "fraud_flag": fraud_flag
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.get("/")
def home():
    return {
        "message": "Banking Fraud Detection Risk Engine Running",
        "version": "1.0.0",
        "status": "healthy"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}

def analyze_risk_factors(transaction: TransactionRequest) -> List[str]:
    risk_factors = []
    
    if transaction.amount > 5000:
        risk_factors.append("High amount transaction")
    elif transaction.amount > 1000:
        risk_factors.append("Moderate amount transaction")
    
    if transaction.country != "PE":
        risk_factors.append("International transaction")
    
    if transaction.transactions_per_day > 20:
        risk_factors.append("High transaction frequency")
    elif transaction.transactions_per_day > 10:
        risk_factors.append("Moderate transaction frequency")
    
    if transaction.account_age_days and transaction.account_age_days < 30:
        risk_factors.append("New account")
    
    if transaction.previous_fraud_count > 0:
        risk_factors.append(f"Previous fraud incidents: {transaction.previous_fraud_count}")
    
    if transaction.online_transaction and transaction.amount > 2000:
        risk_factors.append("High-value online transaction")
    
    if not transaction.card_present and transaction.amount > 3000:
        risk_factors.append("High-value card-not-present transaction")
    
    if transaction.merchant_category == MerchantCategory.TRAVEL and transaction.amount > 1000:
        risk_factors.append("High-value travel transaction")
    
    return risk_factors

def calculate_risk_score(transaction: TransactionRequest, risk_factors: List[str]) -> int:
    risk_score = 0
    
    if transaction.amount > 1000:
        risk_score += min(40, int(transaction.amount / 100))
    
    if transaction.country != "PE":
        risk_score += 30
    
    if transaction.transactions_per_day > 20:
        risk_score += 25
    elif transaction.transactions_per_day > 10:
        risk_score += 15
    
    if transaction.account_age_days and transaction.account_age_days < 30:
        risk_score += 20
    
    if transaction.previous_fraud_count > 0:
        risk_score += transaction.previous_fraud_count * 15
    
    risk_score += random.randint(0, 20)
    
    return min(100, risk_score)

def generate_recommendations(risk_score: int, fraud_flag: bool) -> List[str]:
    recommendations = []
    
    if fraud_flag:
        recommendations.extend([
            "Block transaction immediately",
            "Flag account for review",
            "Notify customer via secure channel",
            "Require additional verification"
        ])
    elif risk_score > 70:
        recommendations.extend([
            "Enhanced verification required",
            "Monitor subsequent transactions",
            "Consider transaction limits"
        ])
    elif risk_score > 50:
        recommendations.extend([
            "Standard verification",
            "Monitor for patterns"
        ])
    else:
        recommendations.append("Process normally")
    
    return recommendations

@app.post("/transaction/analyze", response_model=TransactionResponse)
def analyze_transaction(transaction: TransactionRequest):
    start_time = time.time()
    
    try:
        risk_factors = analyze_risk_factors(transaction)
        risk_score = calculate_risk_score(transaction, risk_factors)
        
        ml_fraud = predict_fraud(transaction.amount, transaction.transactions_per_day)
        ml_fraud_probability = 0.85 if ml_fraud else 0.15
        
        fraud_flag = risk_score > 70 or ml_fraud
        
        if fraud_flag:
            status = TransactionStatus.FLAGGED if risk_score <= 85 else TransactionStatus.REJECTED
        else:
            status = TransactionStatus.APPROVED
        
        processing_time = (time.time() - start_time) * 1000
        
        return TransactionResponse(
            transaction_id=transaction.transaction_id,
            account_id=transaction.account_id,
            status=status,
            risk_score=risk_score,
            ml_fraud_probability=ml_fraud_probability,
            fraud_flag=fraud_flag,
            risk_factors=risk_factors,
            timestamp=datetime.utcnow(),
            processing_time_ms=processing_time
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Transaction analysis failed: {str(e)}")

@app.post("/transaction/batch-analyze", response_model=BatchTransactionResponse)
def analyze_batch_transactions(batch_request: BatchTransactionRequest):
    start_time = time.time()
    results = []
    
    try:
        for transaction in batch_request.transactions:
            response = analyze_transaction(transaction)
            results.append(response)
        
        total_processing_time = (time.time() - start_time) * 1000
        
        summary = {
            "total_transactions": len(results),
            "approved": len([r for r in results if r.status == TransactionStatus.APPROVED]),
            "flagged": len([r for r in results if r.status == TransactionStatus.FLAGGED]),
            "rejected": len([r for r in results if r.status == TransactionStatus.REJECTED]),
            "high_risk": len([r for r in results if r.risk_score > 70]),
            "fraud_detected": len([r for r in results if r.fraud_flag]),
            "avg_risk_score": sum(r.risk_score for r in results) / len(results) if results else 0
        }
        
        return BatchTransactionResponse(
            results=results,
            summary=summary,
            total_processing_time_ms=total_processing_time
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch analysis failed: {str(e)}")

@app.post("/risk/analyze", response_model=RiskAnalysis)
def analyze_risk(transaction: TransactionRequest):
    try:
        risk_factors = analyze_risk_factors(transaction)
        risk_score = calculate_risk_score(transaction, risk_factors)
        
        ml_fraud = predict_fraud(transaction.amount, transaction.transactions_per_day)
        ml_fraud_probability = 0.85 if ml_fraud else 0.15
        
        fraud_flag = risk_score > 70 or ml_fraud
        recommendations = generate_recommendations(risk_score, fraud_flag)
        
        return RiskAnalysis(
            risk_score=risk_score,
            ml_fraud_probability=ml_fraud_probability,
            fraud_flag=fraud_flag,
            risk_factors=risk_factors,
            recommendations=recommendations
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Risk analysis failed: {str(e)}")

@app.get("/account/{account_id}/risk-profile")
def get_account_risk_profile(account_id: str):
    return {
        "account_id": account_id,
        "risk_level": "low",
        "total_transactions": 0,
        "fraud_incidents": 0,
        "last_activity": None,
        "recommendations": ["Monitor new account activity"]
    }

@app.get("/metrics")
def get_system_metrics():
    return {
        "uptime": "1h 23m",
        "total_transactions_processed": 15420,
        "fraud_detection_rate": 0.023,
        "avg_processing_time_ms": 45.2,
        "system_load": "normal"
    }