import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from features.feature_engineering import create_features
from utils.logger import get_logger

logger = get_logger("TRAINING")

def train():
    """
    This function trains the fraud detection model.
    """

    logger.info("Loading raw data")

    # Load raw transaction data
    df = pd.read_csv("data/raw/transactions.csv")

    logger.info("Creating features")

    # Create fraud detection features
    df = create_features(df)

    # Select feature columns
    features = [
        "amount",
        "avg_amount_per_user",
        "amount_ratio",
        "tx_count_24h",
        "new_device"
    ]

    X = df[features]        # Input features
    y = df["fraud_label"]   # Output (0 = normal, 1 = fraud)

    logger.info("Splitting data into train and test")

    # Split data (time based split preferred in real systems)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    logger.info("Training XGBoost model")

    # Create XGBoost model
    model = XGBClassifier(
        n_estimators=100,
        max_depth=5,
        learning_rate=0.1,
        scale_pos_weight=20,  # Handles class imbalance
        eval_metric="logloss"
    )

    # Train model
    model.fit(X_train, y_train)

    logger.info("Saving trained model")

    # Save trained model to disk
    joblib.dump(model, "models/fraud_model.pkl")

    logger.info("Training completed successfully")

if __name__ == "__main__":
    train()
