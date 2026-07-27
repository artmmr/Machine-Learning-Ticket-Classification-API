from fastapi import APIRouter, HTTPException, status

from app.ml.predict_category import predict_category_with_confidence
from app.schemas.prediction import PredictionRequest, PredictionResponse


router = APIRouter(tags=["prediction"])


@router.get(
    "/health",
    tags=["health"],
    summary="Health check",
    description="Returns a simple health status for the API.",
    status_code=status.HTTP_200_OK,
)
def health() -> dict[str, str]:
    """Return a simple health status response."""
    return {"status": "ok"}


@router.post(
    "/predict-category",
    response_model=PredictionResponse,
    summary="Predict a ticket category",
    description="Predict the category for a support-ticket description using the trained classifier.",
    status_code=status.HTTP_200_OK,
)
def predict_category(request: PredictionRequest) -> PredictionResponse:
    """Predict the category for the supplied ticket text."""
    try:
        result = predict_category_with_confidence(request.text)
    except FileNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="The trained model is not available. Train the model before calling this endpoint.",
        ) from exc
    except Exception as exc:  # pragma: no cover - defensive fallback
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Prediction failed due to an internal error.",
        ) from exc

    return PredictionResponse(**result)
