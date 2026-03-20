from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum

class TransactionType(str, Enum):
    DEBIT = "debit"
    CREDIT = "credit"
    TRANSFER = "transfer"
    PAYMENT = "payment"

class TransactionStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    FLAGGED = "flagged"

class MerchantCategory(str, Enum):
    RETAIL = "retail"
    FOOD = "food"
    TRAVEL = "travel"
    ENTERTAINMENT = "entertainment"
    UTILITIES = "utilities"
    HEALTHCARE = "healthcare"
    EDUCATION = "education"
    OTHER = "other"

class TransactionRequest(BaseModel):
    transaction_id: str = Field(..., min_length=1, max_length=50)
    account_id: str = Field(..., min_length=1, max_length=50)
    amount: float = Field(..., gt=0, le=1000000)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    transaction_type: TransactionType
    merchant_id: Optional[str] = Field(None, max_length=50)
    merchant_name: Optional[str] = Field(None, max_length=100)
    merchant_category: Optional[MerchantCategory] = None
    timestamp: datetime
    country: str = Field(..., min_length=2, max_length=2)
    ip_address: Optional[str] = None
    device_id: Optional[str] = Field(None, max_length=100)
    card_present: bool = False
    online_transaction: bool = True
    transactions_per_day: int = Field(default=1, ge=0, le=1000)
    avg_transaction_amount: Optional[float] = Field(None, ge=0)
    account_age_days: Optional[int] = Field(None, ge=0)
    previous_fraud_count: int = Field(default=0, ge=0)

    @validator('amount')
    def validate_amount_precision(cls, v):
        return round(v, 2)

    @validator('currency')
    def validate_currency_code(cls, v):
        return v.upper()

    @validator('country')
    def validate_country_code(cls, v):
        return v.upper()

class TransactionResponse(BaseModel):
    transaction_id: str
    account_id: str
    status: TransactionStatus
    risk_score: int
    ml_fraud_probability: float
    fraud_flag: bool
    risk_factors: List[str]
    timestamp: datetime
    processing_time_ms: float

class RiskAnalysis(BaseModel):
    risk_score: int
    ml_fraud_probability: float
    fraud_flag: bool
    risk_factors: List[str]
    recommendations: List[str]

class BatchTransactionRequest(BaseModel):
    transactions: List[TransactionRequest] = Field(..., min_items=1, max_items=1000)

class BatchTransactionResponse(BaseModel):
    results: List[TransactionResponse]
    summary: dict
    total_processing_time_ms: float
