import pandas as pd

def create_features(df):
    """
    This function takes raw transaction data
    and creates useful features for fraud detection.
    """

    # Create a copy so original data is not changed
    df = df.copy()

    # Convert transaction time into datetime format
    df["transaction_time"] = pd.to_datetime(df["transaction_time"])

    # Sort data by user and time
    df = df.sort_values(["user_id", "transaction_time"])

    # Calculate average transaction amount per user
    df["avg_amount_per_user"] = df.groupby("user_id")["amount"].transform("mean")

    # Compare current amount with user's average
    df["amount_ratio"] = df["amount"] / df["avg_amount_per_user"]

    # Count number of transactions in last 24 hours
    df["tx_count_24h"] = (
        df.groupby("user_id")["transaction_time"]
        .transform(lambda x: x.diff().dt.total_seconds().fillna(0))
    )

    # New device flag (1 = new device, 0 = known device)
    df["new_device"] = df["device_id"].apply(lambda x: 1 if x == "NEW" else 0)

    # Replace missing values with 0
    df.fillna(0, inplace=True)

    return df
