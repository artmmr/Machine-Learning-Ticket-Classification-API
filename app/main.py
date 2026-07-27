from fastapi import FastAPI

from app.api.tickets import router as tickets_router
from app.api.prediction import router as prediction_router


app = FastAPI(
    title="Machine Learning Ticket Classification API",
    description="An end-to-end machine learning application for classifying support tickets.",
    version="0.1.0",
)

app.include_router(tickets_router)
app.include_router(prediction_router)
