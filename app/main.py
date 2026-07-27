from fastapi import FastAPI
from pydantic import BaseModel
from app.ml.predict_category import predict_category_with_confidence
from app.api.tickets import router as tickets_router


app = FastAPI(
    title = "AI Ticket Intelligence API",
    description = "API for predicting ticket categories",
    version = '1.0.0',
)

app.include_router(tickets_router)

class PredictionRequest(BaseModel):
    text: str


class PredictionResponce(BaseModel):
    text: str
    predicted_category: str
    confidence: float


@app.get('/')
def root():
    return {"message": "AI ticket intelligence API is running"}


@app.post("/predict-category", response_model=PredictionResponce)
def predict_category(request: PredictionRequest):
    result = predict_category_with_confidence(request.text)
    return result
