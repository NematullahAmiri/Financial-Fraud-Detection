
import numpy as np
import pandas as pd
import joblib

from pathlib import Path


# --------------------------------------------------
# 1. Load the saved model
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = (
    BASE_DIR / "artifacts" / "final_xgboost_pipeline.joblib"
)

loaded_model = joblib.load(MODEL_PATH)


# --------------------------------------------------
# 2. Expected transaction types and model features
# --------------------------------------------------

ALLOWED_TYPES = [
    "CASH_IN",
    "CASH_OUT",
    "DEBIT",
    "PAYMENT",
    "TRANSFER"
]

MODEL_FEATURES = [
    "step",
    "amount",
    "type_CASH_IN",
    "type_CASH_OUT",
    "type_DEBIT",
    "type_PAYMENT",
    "type_TRANSFER"
]


# --------------------------------------------------
# 3. Validate and prepare transactions
# --------------------------------------------------

def prepare_transactions(data):

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if data.empty:
        raise ValueError("No transactions available.")

    required_columns = ["step", "amount", "type"]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    transactions = data.copy()

    # Validate step
    transactions["step"] = pd.to_numeric(
        transactions["step"],
        errors="coerce"
    )

    if (
        transactions["step"].isna().any()
        or not np.isfinite(transactions["step"]).all()
    ):
        raise ValueError("Step contains invalid numeric values.")

    if (
        (transactions["step"] <= 0).any()
        or (transactions["step"] % 1 != 0).any()
    ):
        raise ValueError(
            "Step must contain positive whole numbers."
        )

    # Validate amount
    transactions["amount"] = pd.to_numeric(
        transactions["amount"],
        errors="coerce"
    )

    if (
        transactions["amount"].isna().any()
        or not np.isfinite(transactions["amount"]).all()
    ):
        raise ValueError("Amount contains invalid numeric values.")

    if (transactions["amount"] < 0).any():
        raise ValueError("Amount cannot be negative.")

    # Validate transaction type
    transactions["type"] = (
        transactions["type"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    if (
        transactions["type"].isna().any()
        or not transactions["type"].isin(ALLOWED_TYPES).all()
    ):
        raise ValueError("Invalid or missing transaction type.")

    # Generate one-hot encoded transaction types
    features = transactions[["step", "amount"]].copy()

    for transaction_type in ALLOWED_TYPES:

        features[f"type_{transaction_type}"] = (
            transactions["type"] == transaction_type
        ).astype(int)

    features = features[MODEL_FEATURES]

    return transactions, features


# --------------------------------------------------
# 4. Generate fraud risk scores and ranking
# --------------------------------------------------

def score_transactions(data, model=loaded_model):

    transactions, features = prepare_transactions(data)

    scores = model.predict_proba(features)[:, 1]

    results = transactions.copy()

    results["fraud_risk_score"] = scores
    results["risk_score_percent"] = scores * 100

    results = results.sort_values(
        by="fraud_risk_score",
        ascending=False,
        kind="stable"
    ).reset_index(drop=True)

    results["risk_rank"] = np.arange(
        1, len(results) + 1
    )

    return results


# --------------------------------------------------
# 5. Prioritize investigations
# --------------------------------------------------

def prioritize_investigations(
    scored_data,
    investigation_capacity
):

    if not isinstance(
        investigation_capacity,
        (int, np.integer)
    ):
        raise TypeError(
            "Investigation capacity must be an integer."
        )

    if investigation_capacity <= 0:
        raise ValueError(
            "Investigation capacity must be positive."
        )

    if scored_data.empty:
        raise ValueError(
            "No scored transactions available."
        )

    if "fraud_risk_score" not in scored_data.columns:
        raise ValueError(
            "Fraud risk scores are missing."
        )

    if investigation_capacity > len(scored_data):
        raise ValueError(
            "Investigation capacity cannot exceed "
            "available transactions."
        )

    ranked_data = scored_data.sort_values(
        by="fraud_risk_score",
        ascending=False,
        kind="stable"
    ).reset_index(drop=True)

    investigation_queue = ranked_data.head(
        investigation_capacity
    ).copy()

    remaining_transactions = ranked_data.iloc[
        investigation_capacity:
    ].copy()

    ranked_data["investigation_status"] = np.where(
        ranked_data.index < investigation_capacity,
        "Selected for Investigation",
        "Not Selected"
    )

    investigation_queue["investigation_status"] = (
        "Selected for Investigation"
    )

    summary = {
        "Total Transactions": len(ranked_data),
        "Investigation Capacity": investigation_capacity,
        "Transactions Selected": len(investigation_queue),
        "Transactions Not Selected": len(remaining_transactions),
        "Investigation Workload (%)": (
            investigation_capacity / len(ranked_data) * 100
        ),
        "Average Selected Risk Score (%)": (
            investigation_queue["fraud_risk_score"].mean() * 100
        )
    }

    return (
        ranked_data,
        investigation_queue,
        remaining_transactions,
        summary
    )
