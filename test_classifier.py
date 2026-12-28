import pytest
from classifier import predict_ticket, train_model


@pytest.fixture(scope="module")
def model():
    return train_model()


def test_billing_prediction(model):
    assert predict_ticket(model, "I need a refund for my payment") == "Billing"


def test_technical_prediction(model):
    assert predict_ticket(model, "The app keeps crashing with an error") == "Technical"


def test_account_prediction(model):
    assert predict_ticket(model, "I forgot my password and cannot log in") == "Account"


def test_empty_string_raises_error(model):
    with pytest.raises(ValueError):
        predict_ticket(model, "")


def test_whitespace_string_raises_error(model):
    with pytest.raises(ValueError):
        predict_ticket(model, "   ")


def test_output_is_valid_category(model):
    result = predict_ticket(model, "charged twice on credit card")
    assert result in {"Billing", "Technical", "Account"}