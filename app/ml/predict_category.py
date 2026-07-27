from pathlib import Path
from typing import Any

import joblib


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "category_model.pkl"
_MODEL = None


def load_model() -> Any:
    """Load the trained category prediction model once and cache it."""
    global _MODEL

    if _MODEL is not None:
        return _MODEL

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}")

    try:
        _MODEL = joblib.load(MODEL_PATH)
    except Exception as exc:  # pragma: no cover - defensive fallback
        raise RuntimeError(f"The trained model could not be loaded from {MODEL_PATH}") from exc

    return _MODEL


def predict_category(text: str) -> str:
    """Predict the category for a ticket text."""
    model = load_model()
    prediction = model.predict([text])
    return prediction[0]


def predict_category_with_confidence(text: str) -> dict[str, Any]:
    """Predict a category and confidence score for a ticket text."""
    model = load_model()
    prediction = model.predict([text])[0]
    probabilities = model.predict_proba([text])[0]

    confidence = max(probabilities)

    return {
        "text": text,
        "predicted_category": prediction,
        "confidence": round(float(confidence), 3),
    }


def main() -> None:
    examples = [
        "The user cannot login to the dashboard",
        "The pump makes abnormal noise",
        "The invoice total is incorrect",
        "Employee needs a contract update",
        "The heating system is broken",
    ]

    for example in examples:
        result = predict_category_with_confidence(example)
        print(result)


if __name__ == "__main__":
    main()
    