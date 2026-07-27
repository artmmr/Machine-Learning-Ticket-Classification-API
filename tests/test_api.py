from fastapi.testclient import TestClient

from app.main import app
from app.schemas.prediction import PredictionRequest, PredictionResponse


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_endpoint_accepts_valid_input():
    response = client.post(
        "/predict-category",
        json={"text": "The VPN is not working for remote employees"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["text"] == "The VPN is not working for remote employees"
    assert payload["predicted_category"] in {"IT", "Engineering", "Finance", "HR", "Maintenance"}
    assert 0.0 <= payload["confidence"] <= 1.0


def test_predict_endpoint_rejects_empty_input():
    response = client.post("/predict-category", json={"text": ""})
    assert response.status_code == 422


def test_predict_endpoint_rejects_short_input():
    response = client.post("/predict-category", json={"text": "ok"})
    assert response.status_code == 422


def test_predict_endpoint_rejects_long_input():
    long_text = "x" * 2001
    response = client.post("/predict-category", json={"text": long_text})
    assert response.status_code == 422


def test_prediction_schema_models_are_usable():
    request_model = PredictionRequest(text="Valid input")
    response_model = PredictionResponse(
        text="Valid input",
        predicted_category="IT",
        confidence=0.87,
    )

    assert request_model.text == "Valid input"
    assert response_model.predicted_category == "IT"


def test_confidence_is_within_expected_range():
    response = client.post(
        "/predict-category",
        json={"text": "The invoice amount is wrong"},
    )
    payload = response.json()
    assert 0.0 <= payload["confidence"] <= 1.0


def test_missing_model_returns_controlled_error(monkeypatch):
    import app.ml.predict_category as predict_module

    def raise_missing_model() -> None:
        raise FileNotFoundError("missing")

    monkeypatch.setattr(predict_module, "load_model", raise_missing_model)

    response = client.post("/predict-category", json={"text": "A valid ticket description"})
    assert response.status_code == 503
    assert "trained model" in response.json()["detail"].lower()
