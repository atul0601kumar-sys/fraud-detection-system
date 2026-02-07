from inference.predict import predict

def test_prediction_output_format():
    """
    This test checks whether prediction output
    contains required keys.
    """

    sample_transaction = {
        "user_id": 1,
        "amount": 100,
        "transaction_time": "2024-01-01 10:00:00",
        "device_id": "KNOWN"
    }

    result = predict(sample_transaction)

    # Check output keys
    assert "fraud_probability" in result
    assert "fraud_prediction" in result
