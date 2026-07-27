# AI Ticket Classification API

This project provides a small end-to-end machine learning workflow for classifying support tickets.

## Features

- Text preprocessing and feature engineering
- Model training and evaluation
- FastAPI inference service
- Pydantic request validation
- REST API endpoints
- Reproducible training and prediction workflows

## Project structure

- app/main.py: application entrypoint
- app/api/tickets.py: API routes for ticket data
- app/ml/: training and inference logic
- app/schemas/: request and response schemas
- app/services/: service layer helpers
- sql/: database schema and seed SQL
- tests/: automated tests

## Quick start

1. Create and activate a virtual environment.
2. Install dependencies: pip install -r requirements.txt
3. Train the model: python -m app.ml.train_category_model
4. Start the API: uvicorn app.main:app --reload

## Example

Send a POST request to /predict-category with a JSON body like:

```json
{
  "text": "The VPN is not working for remote employees"
}
```
