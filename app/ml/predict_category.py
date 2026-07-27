from pathlib import Path
import joblib 


MODEL_PATH = Path("app/ml/models/category_model.pkl")


def load_model():
    """ Load trained category prediction model """
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"model not found: {MODEL_PATH}")
    
    return joblib.load(MODEL_PATH)


def predict_category(text: str) -> str:
    """Predict ticket category from text."""
    model = load_model()
    prediction = model.predict([text])
    return prediction[0]


def predict_category_with_confidence(text: str) -> dict:
    """ predict ticket catogiry and confidence score """

    model = load_model()
    prediction = model.predict([text])[0]
    probabilities = model.predict_proba([text])[0]

    confidence = max(probabilities)

    return {
        'text': text, 
        'predicted_category': prediction,
        'confidence': round(float(confidence), 3)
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
    