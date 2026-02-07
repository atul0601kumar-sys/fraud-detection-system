from fastapi import FastAPI
from inference.predict import predict

# Create FastAPI application
app = FastAPI(title="Fraud Detection System")

@app.post("/predict")
def fraud_prediction(transaction: dict):
    """
    API endpoint to predict fraud.
    """

    # Call prediction function
    result = predict(transaction)

    return result
