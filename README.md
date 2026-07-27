# Machine Learning Ticket Classification API

> An end-to-end machine learning application that classifies internal support tickets and serves predictions through a structured FastAPI REST API.

> The current model is trained on a small synthetic dataset for portfolio and architectural demonstration purposes. It is not intended for production use without additional real-world data, validation, monitoring, security controls, and deployment infrastructure.

## Overview

This project demonstrates a compact ML workflow for support-ticket classification. It includes:

- text preprocessing and feature engineering;
- a baseline TF-IDF + logistic-regression classifier;
- model training and evaluation scripts;
- a FastAPI inference service;
- Pydantic request and response validation;
- REST API endpoints for health checks and predictions.

## Purpose

The goal of the project is to showcase a simple but complete AI/ML engineering workflow for portfolio purposes. It focuses on readability, maintainability, and a clear separation between data preparation, model training, inference logic, and API routing.

## Supported categories

The current classifier is trained to recognize these ticket categories:

- IT
- Engineering
- Finance
- HR
- Maintenance

## Prediction flow

1. A request is received by the FastAPI app.
2. The input text is validated by Pydantic.
3. The inference layer loads the trained model from disk.
4. The model returns a predicted category and confidence score.
5. The API returns a structured JSON response.

## Project structure

```text
app/
  api/            # API routes and health/prediction endpoints
  db/             # SQLAlchemy models and database session setup
  ml/             # Training, preprocessing, and prediction logic
  schemas/        # Pydantic request/response schemas
  services/       # Thin service helpers for inference
sql/              # SQL schema and seed scripts
tests/            # API and service tests
```

## Technology stack

- Python 3.10+
- FastAPI
- Pydantic
- SQLAlchemy
- scikit-learn
- pandas
- joblib
- pytest
- Uvicorn

## Installation

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Train the model

```bash
python -m app.ml.train_category_model
```

This script creates a small synthetic training dataset, trains a baseline classifier, prints illustrative evaluation metrics, and saves the model artifact to [app/ml/models/category_model.pkl](app/ml/models/category_model.pkl).

## Start the API

```bash
uvicorn app.main:app --reload
```

## Swagger documentation

Once the server is running, open:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## Example request

```bash
curl -X POST "http://127.0.0.1:8000/predict-category" \
  -H "Content-Type: application/json" \
  -d '{"text":"The VPN is not working for remote employees"}'
```

## Example response

```json
{
  "text": "The VPN is not working for remote employees",
  "predicted_category": "IT",
  "confidence": 0.812
}
```

## Run tests

```bash
pytest
```

## Model evaluation notes

The current evaluation is illustrative because the dataset is small and synthetic. It uses a deterministic train/test split, TF-IDF features, and logistic regression. The metrics should be interpreted as a portfolio demonstration rather than a production-grade benchmark.

## Limitations

- The training data is synthetic and limited in size.
- The model is not validated on real support tickets.
- No monitoring, authentication, or deployment infrastructure is included.
- The current implementation is meant for demonstration and learning.

## Planned improvements

- add real-world labeled ticket data;
- compare multiple algorithms and feature engineering approaches;
- add database-backed persistence and analytics endpoints;
- add model versioning and retraining workflows;
- add deployment and monitoring configuration.
