from app.services.ticket_service import predict_ticket


def test_predict_ticket_returns_expected_shape():
    result = predict_ticket("The VPN is not working for remote employees")

    assert result["predicted_category"] in {"IT", "Engineering", "Finance", "HR", "Maintenance"}
    assert 0.0 <= result["confidence"] <= 1.0
    assert result["text"] == "The VPN is not working for remote employees"
