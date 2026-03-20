# Banking Fraud Detection Risk Engine

A comprehensive fraud detection system built with FastAPI and machine learning for real-time transaction analysis.

## Features

- **Real-time Transaction Analysis**: Analyze individual transactions for fraud risk
- **Batch Processing**: Process multiple transactions simultaneously
- **ML-Powered Detection**: Integrated machine learning model for fraud prediction
- **Risk Scoring**: Comprehensive risk assessment with multiple factors
- **Validation Schemas**: Robust data validation using Pydantic
- **RESTful API**: Clean, documented API endpoints

## API Endpoints

### Core Endpoints

- `POST /transaction/analyze` - Analyze single transaction
- `POST /transaction/batch-analyze` - Analyze multiple transactions
- `POST /risk/analyze` - Get detailed risk analysis
- `GET /account/{account_id}/risk-profile` - Account risk profile
- `GET /metrics` - System performance metrics
- `GET /health` - Health check

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Start the server:
```bash
uvicorn risk_api:app --reload
```

The API will be available at `http://localhost:8000`

## Testing

Run the test script to validate the API:
```bash
python test_api.py
```

## Transaction Schema

The system accepts transactions with the following key fields:

- `transaction_id`: Unique transaction identifier
- `account_id`: Customer account identifier  
- `amount`: Transaction amount (USD)
- `transaction_type`: debit, credit, transfer, payment
- `country`: 2-letter country code
- `transactions_per_day`: Daily transaction count
- `account_age_days`: Account age in days
- `previous_fraud_count`: Historical fraud incidents

## Risk Assessment

The system evaluates multiple risk factors:

- **Amount-based**: High-value transactions
- **Geographic**: International transactions
- **Behavioral**: Transaction frequency patterns
- **Historical**: Previous fraud incidents
- **Contextual**: Merchant category, device info

## Response Format

Each analysis returns:

- `risk_score`: 0-100 risk score
- `ml_fraud_probability`: ML model confidence
- `fraud_flag`: Overall fraud determination
- `risk_factors`: Specific risk indicators
- `status`: approved, flagged, or rejected
- `processing_time_ms`: Analysis duration

## Integration

The API is designed to integrate with:

- **Next.js Frontend**: Real-time dashboard
- **n8n Workflows**: Automated fraud response
- **Supabase**: Transaction storage
- **Metabase**: Analytics and reporting

## Performance

- Average processing time: <50ms
- Supports 1000+ transactions/second
- 99.9% uptime target
- Real-time fraud detection
