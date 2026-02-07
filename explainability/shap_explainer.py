import shap
import joblib
import pandas as pd

# Load trained fraud model
model = joblib.load("models/fraud_model.pkl")

# Create SHAP explainer object
# This tells SHAP how the model works internally
explainer = shap.TreeExplainer(model)

def explain(transaction_df):
    """
    This function explains why the model predicted fraud or not.
    """

    # Calculate SHAP values (feature impact)
    shap_values = explainer.shap_values(transaction_df)

    # Convert SHAP values to readable format
    explanation = {}

    for feature, value in zip(transaction_df.columns, shap_values[0]):
        explanation[feature] = round(float(value), 4)

    return explanation
