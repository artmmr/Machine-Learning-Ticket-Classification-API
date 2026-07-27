from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        examples=["The VPN is not working for remote employees"],
    )


class PredictionResponse(BaseModel):
    text: str
    predicted_category: str
    confidence: float = Field(..., ge=0.0, le=1.0)
