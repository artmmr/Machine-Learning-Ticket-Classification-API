from app.ml.predict_category import predict_category_with_confidence


def predict_ticket(text: str) -> dict:
    """Return prediction result for a ticket text."""
    return predict_category_with_confidence(text)
