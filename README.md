# Financial Transaction Fraud Risk Scoring & Investigation Prioritization

An end-to-end machine learning project that analyzes financial transactions, assigns risk scores, and helps prioritize limited fraud investigation resources.

**Live Application:** [Launch the Streamlit App](https://financial-fraud-detection-29bwve5fxwkkeimvmf9xne.streamlit.app/)

**GitHub Repository:** [Financial-Fraud-Detection](https://github.com/NematullahAmiri/Financial-Fraud-Detection)

---

## 1. Project Overview

Financial institutions process large volumes of transactions, making it difficult for investigation teams to review every transaction equally.

This project demonstrates a machine learning approach to financial transaction risk scoring. It uses transaction characteristics to identify potentially suspicious activity and rank transactions according to their model-generated risk scores.

The application provides an investigation prioritization workflow, allowing users to define an investigation capacity and focus attention on the highest-ranked transactions.

## 2. Business Problem

Financial institutions face several challenges:

- High volumes of daily financial transactions.
- A very low proportion of fraudulent transactions.
- Limited investigation resources.
- Difficulty prioritizing transactions for manual review.
- The need to support risk-based decision-making.

**Business objective:** Develop an analytical prototype that supports transaction risk assessment and prioritizes transactions for further investigation.

## 3. Dataset

The project uses the PaySim synthetic mobile money transaction dataset.

| Dataset characteristic | Description |
|---|---:|
| Total transactions | 1,048,575 |
| Total original variables | 11 |
| Fraudulent transactions | 1,142 |
| Legitimate transactions | 1,047,433 |
| Fraud prevalence | Approximately 0.11% |
| Fraud-to-legitimate imbalance | Approximately 1:917 |

The dataset contains transaction information such as transaction type, amount, time step, origin account, and destination account.

The dataset is synthetic and does not represent actual bank customer transactions.

## 4. Analytical Methodology

The project followed an end-to-end data science workflow:

1. Business problem understanding
2. Data understanding
3. Data quality assessment
4. Exploratory data analysis
5. Data preparation
6. Feature engineering and selection
7. Model development
8. Model evaluation
9. Risk scoring and investigation prioritization
10. Streamlit application deployment

A temporal train-test split was used to evaluate models on later transaction periods.

The final deployed XGBoost pipeline uses transaction time step, amount, and transaction type information. Account identifiers and balance variables were excluded from the deployed feature set.

## 5. Model Evaluation

Several machine learning models were evaluated, including Logistic Regression, Decision Tree, Random Forest, and XGBoost.

The evaluation considered the challenges of severe class imbalance, including precision, recall, F1-score, and Precision-Recall AUC.

The comparison showed that different models offered different advantages:

- Random Forest achieved a test Precision-Recall AUC of approximately 0.24.
- XGBoost achieved a test recall of approximately 0.42 and Precision-Recall AUC of approximately 0.16.
- Decision Tree achieved a test recall of approximately 0.71 and detected 38 fraud cases within the evaluated top-100 investigation budget.

The deployed application uses the final XGBoost pipeline. The Decision Tree results demonstrate that model selection can depend on the investigation team's operational priorities and review capacity.

## 6. Streamlit Application

The application allows users to:

- Upload a compatible transaction CSV file.
- Validate transaction input fields.
- Generate model-based risk scores.
- Rank transactions by risk score.
- Set an investigation capacity.
- Generate a prioritized investigation queue.
- Review selected and remaining transactions.
- Download scored transaction results.

**Required CSV columns:**

- `step`
- `amount`
- `type`

The optional column `transaction_id` can be used to identify transactions.

Supported transaction types are `CASH_IN`, `CASH_OUT`, `DEBIT`, `PAYMENT`, and `TRANSFER`.

## 7. Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit
- Joblib
- GitHub

## 8. Business Value

The project demonstrates how machine learning can support:

- Risk-based transaction screening.
- Investigation workload prioritization.
- More structured allocation of investigation resources.
- Data-driven financial risk analysis.
- Analytical decision-support workflows.

## 9. Important Limitations

This is a research and portfolio demonstration built using synthetic PaySim data.

- The model has not been validated on real financial institution transaction data.
- Its performance may not transfer to other financial institutions or transaction environments.
- Risk scores are model-generated scores, not calibrated probabilities of fraud.
- A high risk score does not establish that a transaction is fraudulent.
- Human investigation and independent verification remain necessary.
- The application is not a production banking integration and should not receive confidential customer or financial data.

Organizations using different transaction systems would need appropriate data mapping, feature engineering, validation, and model redevelopment or recalibration before operational use.

## 10. Project Files

```text
Financial-Fraud-Detection/
│
├── app.py
├── fraud_scoring.py
├── requirements.txt
├── artifacts/
│   ├── final_xgboost_pipeline.joblib
│   └── model_metadata.json
└── README.md
```

## 11. Author

**Nematullah Amiri**  
Business Intelligence & Project Analytics Consultant

Portfolio: https://nematullahamiri.github.io/  
GitHub: https://github.com/NematullahAmiri  
LinkedIn: https://www.linkedin.com/in/nematullah-amiri-pmp%C2%AE-mba-12b50941/

---

*This project demonstrates the application of data science and machine learning to financial risk analytics and operational decision support.*
