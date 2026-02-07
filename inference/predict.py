

"""
This file is responsible for:
1. Loading the trained fraud detection model
2. Creating features for incoming transactions
3. Predicting fraud probability
4. Applying business logic (threshold)
5. Returning prediction result in a simple format
"""

# -----------------------------
# Import required libraries
# -----------------------------

import joblib              # To load saved ML model
import pandas as pd        # To work with tabular data

# Import feature engineering function
from features.feature_engineering import create_features

# Import explainability (SHAP)
from explainability.shap_explainer import explain

# Import monitoring logger
from monitoring.model_monitor import log_prediction

# -----------------------------
# Load trained model (once)
# -----------------------------

# Load the trained fraud detection model from disk
model = joblib.load("models/fraud_model.pkl")

# -----------------------------
# Business cost configuration
# -----------------------------

# Cost of blocking a genuine customer
FALSE_POSITIVE_COST = 1

# Cost of missing a fraud transaction
FALSE_NEGATIVE_COST = 10

# Calculate optimal threshold using business cost
# Higher cost for fraud → lower threshold
THRESHOLD = FALSE_NEGATIVE_COST / (FALSE_POSITIVE_COST + FALSE_NEGATIVE_COST)

# -----------------------------
# Main prediction function
# -----------------------------

def predict(transaction: dict):
    """
    This function takes ONE transaction as input
    and returns fraud prediction results.

    Input example:
    {
        "user_id": 12,
        "amount": 2500,
        "transaction_time": "2024-01-01 12:30:00",
        "device_id": "NEW"
    }
    """

    # -----------------------------
    # Convert input to DataFrame
    # -----------------------------

    # Convert dictionary input into a pandas DataFrame
    df = pd.DataFrame([transaction])

    # -----------------------------
    # Create features
    # -----------------------------

    # Generate same features used during training
    df_features = create_features(df)

    # List of features used by the model
    feature_columns = [
        "amount",
        "avg_amount_per_user",
        "amount_ratio",
        "tx_count_24h",
        "new_device"
    ]

    # -----------------------------
    # Model prediction
    # -----------------------------

    # Get fraud probability (value between 0 and 1)
    fraud_probability = model.predict_proba(
        df_features[feature_columns]
    )[0][1]

    # -----------------------------
    # Apply business threshold
    # -----------------------------

    # Decide fraud or not based on cost-aware threshold
    is_fraud = fraud_probability >= THRESHOLD

    # -----------------------------
    # Explain prediction (SHAP)
    # -----------------------------

    # Generate explanation for model decision
    explanation = explain(df_features[feature_columns])

    # -----------------------------
    # Log prediction (monitoring)
    # -----------------------------

    # Log prediction details for monitoring
    log_prediction(fraud_probability, is_fraud)

    # -----------------------------
    # Return final response
    # -----------------------------

    return {
        "fraud_probability": round(float(fraud_probability), 4),
        "fraud_prediction": int(is_fraud),
        "threshold_used": round(THRESHOLD, 4),
        "explanation": explanation
    }
