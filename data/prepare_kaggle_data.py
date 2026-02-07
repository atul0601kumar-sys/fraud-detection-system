import pandas as pd
from datetime import datetime, timedelta

# -------------------------------
# STEP 1: Load Kaggle dataset
# -------------------------------

# Read original Kaggle CSV file
df = pd.read_csv("data/raw/creditcard.csv")

# -------------------------------
# STEP 2: Rename columns
# -------------------------------

# Rename columns to match our fraud detection system
df.rename(columns={
    "Amount": "amount",
    "Class": "fraud_label"
}, inplace=True)

# -------------------------------
# STEP 3: Create transaction_time
# -------------------------------

# Kaggle 'Time' is seconds elapsed since first transaction
# We convert it into a real timestamp

start_time = datetime(2024, 1, 1)

df["transaction_time"] = df["Time"].apply(
    lambda x: start_time + timedelta(seconds=int(x))
)

# -------------------------------
# STEP 4: Create user_id
# -------------------------------

# Kaggle dataset does not have user IDs
# We simulate users by grouping transactions

df["user_id"] = df.index % 1000   # 1000 simulated users

# -------------------------------
# STEP 5: Create device_id
# -------------------------------

# Simulate device behavior
# Most transactions are from known devices

df["device_id"] = "KNOWN"
df.loc[df.sample(frac=0.1).index, "device_id"] = "NEW"

# -------------------------------
# STEP 6: Select required columns
# -------------------------------

final_df = df[
    [
        "user_id",
        "amount",
        "transaction_time",
        "device_id",
        "fraud_label"
    ]
]

# -------------------------------
# STEP 7: Save processed data
# -------------------------------

final_df.to_csv(
    "data/raw/transactions.csv",
    index=False
)

print("✅ Kaggle dataset successfully adapted for fraud detection system")
print(final_df.head())
