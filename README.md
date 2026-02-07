Fraud Detection System — Production-Grade ML Project
📌 Overview

This project implements a production-ready, real-time fraud detection system designed for high-volume transactional platforms (e-commerce / fintech use cases).

The focus is not just model training, but end-to-end ML system design, including:

Feature engineering

Imbalanced learning

Explainability

Monitoring

CI/CD

Deployment-ready inference

The system is data-agnostic by design and validated using a public credit-card fraud dataset.
The same architecture can ingest live transaction streams with delayed labels.

🎯 Problem Statement

Fraud detection systems must:

Detect rare fraudulent events (<1%)

Operate under strict latency constraints

Minimize false positives (customer friction)

Handle delayed and noisy labels

Provide explainable decisions

This project addresses all of the above at a system level, not just model level.

🏗️ High-Level Architecture
Transaction
   ↓
Feature Engineering
   ↓
ML Scoring (Tree-based Model)
   ↓
Cost-Aware Decision Engine
   ↓
Allow / Block
   ↓
Monitoring + Feedback Loop


Key design choice: layered, modular components that can evolve independently.

🧠 Modeling Approach
Why Tree-Based Models?

Fraud data is tabular and behavior-driven

Tree models (XGBoost-style) provide:

Strong performance on tabular data

Very low inference latency

Built-in handling of non-linear patterns

Explainability (SHAP)

Deep learning is intentionally not the default choice due to explainability and latency constraints.

⚖️ Class Imbalance Handling

Fraud rate is extremely low (~0.1–0.2%).

Techniques used:

Class-weighted learning

Cost-based decision threshold

Business-aligned evaluation metrics

Accuracy is explicitly avoided as a primary metric.

💼 Business-Aware Decision Logic

Instead of a fixed threshold (e.g. 0.5), the system uses:

Threshold = Cost(Fraud Missed) / (Cost(Fraud Missed) + Cost(False Block))


This aligns model decisions with real business impact, not offline metrics.

🔍 Explainability

Every prediction includes reason codes using SHAP:

Feature-level contribution to fraud score

Human-readable explanations

Audit-friendly design

This is critical for:

Customer support

Regulatory review

Trust and transparency

📊 Monitoring & Drift Detection

The system logs:

Fraud probability distribution

Decision outcomes

Business signals (approval rate, fraud rate)

This enables:

Early detection of data / concept drift

Safe threshold adjustments

Controlled retraining

🔄 CI/CD & MLOps

A lightweight CI/CD pipeline is implemented using GitHub Actions:

On every commit:

Run unit tests

Train model

Validate model artifacts

Prevent broken code/models from being deployed

This mirrors real production ML workflows.

🐳 Deployment

Inference served via FastAPI

Fully Dockerized

Ready for cloud / container platforms

📁 Project Structure
fraud_detection_system/
│
├── api/                # FastAPI inference service
├── config/             # Central configuration
├── data/               # Data adapters (no raw data committed)
├── features/           # Feature engineering
├── models/             # Model training logic
├── inference/          # Prediction pipeline
├── monitoring/         # Logging & monitoring
├── explainability/     # SHAP explanations
├── tests/              # Unit tests
├── .github/workflows/  # CI/CD pipeline
├── Dockerfile
├── requirements.txt
└── README.md

📦 Dataset Note (Important)

Raw datasets are intentionally excluded from the repository.

Reason:

Large datasets should not be version-controlled

Mirrors real-world ML systems where data is ingested separately

For validation, the pipeline was tested using a public credit-card fraud dataset.
A small adapter script converts it into the required schema.

▶️ How to Run Locally
# Create environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Prepare data (after downloading dataset separately)
python data/prepare_kaggle_data.py

# Train model
python models/train_model.py

# Start API
uvicorn api.app:app --reload


Open:

http://127.0.0.1:8000/docs

🧪 Sample Prediction
{
  "user_id": 42,
  "amount": 2500,
  "transaction_time": "2024-01-02 10:30:00",
  "device_id": "NEW"
}


Response includes:

Fraud probability

Final decision

Threshold used

Explanation
