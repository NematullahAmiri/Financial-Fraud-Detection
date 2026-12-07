
import streamlit as st
import pandas as pd
import json

from pathlib import Path

from fraud_scoring import (
    score_transactions,
    prioritize_investigations
)


# --------------------------------------------------
# 1. Application configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Financial Fraud Detection",
    page_icon="🛡️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent


# --------------------------------------------------
# 2. Load model metadata
# --------------------------------------------------

METADATA_PATH = (
    BASE_DIR / "artifacts" / "model_metadata.json"
)

with open(METADATA_PATH, "r") as file:
    metadata = json.load(file)


# --------------------------------------------------
# 3. Application header
# --------------------------------------------------

st.title("🛡️ Financial Fraud Detection Platform")

st.markdown(
    """
    An interactive financial transaction risk-scoring
    and investigation-prioritization prototype powered
    by Machine Learning.
    """
)

st.warning(
    "Research prototype using synthetic PaySim data. "
    "Risk scores are model scores, not calibrated fraud probabilities. "
    "All flagged transactions require human review."
)

st.divider()


# --------------------------------------------------
# 4. Model information
# --------------------------------------------------

st.subheader("Model Information")

col1, col2, col3 = st.columns(3)

col1.metric("Model", metadata["model"])

col2.metric(
    "Training Transactions",
    f'{metadata["training_transactions"]:,}'
)

col3.metric(
    "Training Fraud Cases",
    f'{metadata["training_fraud_cases"]:,}'
)

st.divider()


# --------------------------------------------------
# 5. CSV input instructions and sample
# --------------------------------------------------

st.subheader("Upload Transaction Data")

st.markdown(
    """
    Upload a CSV file containing transaction records.

    **Required columns:**
    - `step`: Transaction time-step (positive whole number)
    - `amount`: Transaction amount (non-negative number)
    - `type`: Transaction type (`CASH_IN`, `CASH_OUT`,
      `DEBIT`, `PAYMENT`, or `TRANSFER`)

    An optional `transaction_id` column can identify records.
    Other additional columns are retained in the output.
    """
)

sample_data = pd.DataFrame({
    "transaction_id": [
        "TXN_001",
        "TXN_002",
        "TXN_003",
        "TXN_004",
        "TXN_005"
    ],
    "step": [25, 25, 26, 26, 27],
    "amount": [5000, 250000, 75000, 1200000, 35000],
    "type": [
        "PAYMENT",
        "TRANSFER",
        "CASH_OUT",
        "TRANSFER",
        "CASH_IN"
    ]
})

st.download_button(
    "Download Sample Transaction CSV",
    data=sample_data.to_csv(index=False).encode("utf-8"),
    file_name="sample_transactions.csv",
    mime="text/csv"
)

uploaded_file = st.file_uploader(
    "Choose a transaction CSV file",
    type=["csv"]
)


# --------------------------------------------------
# 6. Read and validate uploaded data
# --------------------------------------------------

if uploaded_file is not None:

    try:
        uploaded_data = pd.read_csv(uploaded_file)

        if uploaded_data.empty:

            st.error(
                "The uploaded CSV contains no transaction records. "
                "Please upload a non-empty file."
            )

        else:

            required_columns = {
                "step",
                "amount",
                "type"
            }

            missing_columns = (
                required_columns - set(uploaded_data.columns)
            )

            if missing_columns:

                st.error(
                    "Missing required columns: "
                    + ", ".join(sorted(missing_columns))
                )

            else:

                st.success("CSV file uploaded successfully.")

                st.write("Transaction Data Preview")

                st.dataframe(
                    uploaded_data.head(10),
                    use_container_width=True
                )

                st.write(
                    f"Total uploaded transactions: "
                    f"{len(uploaded_data):,}"
                )

                st.divider()


                # ------------------------------------------
                # 7. Investigation capacity
                # ------------------------------------------

                st.subheader("Investigation Settings")

                investigation_capacity = st.number_input(
                    "Investigation Capacity",
                    min_value=1,
                    max_value=len(uploaded_data),
                    value=min(100, len(uploaded_data)),
                    step=1
                )


                # ------------------------------------------
                # 8. Run fraud risk analysis
                # ------------------------------------------

                if st.button(
                    "Run Fraud Risk Analysis",
                    type="primary"
                ):

                    try:

                        with st.spinner(
                            "Analyzing transactions..."
                        ):

                            scored_data = score_transactions(
                                uploaded_data
                            )

                            (
                                ranked_data,
                                investigation_queue,
                                remaining_transactions,
                                summary
                            ) = prioritize_investigations(
                                scored_data,
                                investigation_capacity
                            )

                        st.success(
                            "Fraud risk analysis completed successfully."
                        )


                        # ----------------------------------
                        # 9. Dashboard metrics
                        # ----------------------------------

                        st.subheader("Investigation Dashboard")

                        c1, c2, c3, c4 = st.columns(4)

                        c1.metric(
                            "Total Transactions",
                            f'{summary["Total Transactions"]:,}'
                        )

                        c2.metric(
                            "Selected for Investigation",
                            f'{summary["Transactions Selected"]:,}'
                        )

                        c3.metric(
                            "Not Selected",
                            f'{summary["Transactions Not Selected"]:,}'
                        )

                        c4.metric(
                            "Investigation Workload",
                            f'{summary["Investigation Workload (%)"]:.2f}%'
                        )

                        st.metric(
                            "Average Selected Risk Score",
                            f'{summary["Average Selected Risk Score (%)"]:.2f}%'
                        )

                        st.divider()


                        # ----------------------------------
                        # 10. Investigation queue
                        # ----------------------------------

                        st.subheader("Investigation Queue")

                        st.dataframe(
                            investigation_queue,
                            use_container_width=True
                        )

                        st.divider()


                        # ----------------------------------
                        # 11. Complete transaction ranking
                        # ----------------------------------

                        st.subheader("All Ranked Transactions")

                        st.dataframe(
                            ranked_data,
                            use_container_width=True
                        )


                        # ----------------------------------
                        # 12. Remaining transactions
                        # ----------------------------------

                        with st.expander(
                            "View Transactions Not Selected"
                        ):

                            st.dataframe(
                                remaining_transactions,
                                use_container_width=True
                            )

                        st.divider()


                        # ----------------------------------
                        # 13. Download reports
                        # ----------------------------------

                        st.subheader("Download Reports")

                        queue_csv = (
                            investigation_queue
                            .to_csv(index=False)
                            .encode("utf-8")
                        )

                        ranked_csv = (
                            ranked_data
                            .to_csv(index=False)
                            .encode("utf-8")
                        )

                        d1, d2 = st.columns(2)

                        with d1:

                            st.download_button(
                                "Download Investigation Queue",
                                data=queue_csv,
                                file_name="investigation_queue.csv",
                                mime="text/csv"
                            )

                        with d2:

                            st.download_button(
                                "Download All Ranked Transactions",
                                data=ranked_csv,
                                file_name="all_ranked_transactions.csv",
                                mime="text/csv"
                            )

                    except (ValueError, TypeError) as error:

                        st.error(
                            f"Input validation error: {error}"
                        )

                    except Exception as error:

                        st.error(
                            f"An unexpected analysis error occurred: {error}"
                        )

    except Exception as error:

        st.error(
            f"Unable to read the uploaded CSV file: {error}"
        )


# --------------------------------------------------
# 14. Footer
# --------------------------------------------------

st.divider()

st.caption(
    "Financial Fraud Detection | XGBoost | "
    "PaySim Synthetic Dataset | Portfolio Demonstration"
)
