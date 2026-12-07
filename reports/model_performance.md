# Model Performance and Evaluation Report

## 1. Evaluation Overview

The Financial Fraud Detection project evaluates machine learning models for identifying potentially fraudulent mobile money transactions in a highly imbalanced dataset.

The dataset contains 1,048,575 transactions, of which only 1,142 are labeled as fraudulent. This represents approximately 0.11% of all transactions.

Due to the severe class imbalance, accuracy alone is insufficient for evaluating model performance.

The evaluation therefore considers precision, recall, F1-score, and Precision-Recall AUC (PR-AUC).

## 2. Evaluation Strategy

A temporal train-test split was implemented to preserve transaction chronology and evaluate model performance on later transaction periods.

| Dataset | Transaction steps | Transactions | Fraud cases |
|---|---|---:|---:|
| Training | 1–37 | 733,825 | 430 |
| Testing | 38–95 | 314,750 | 712 |

This approach helps assess how models perform when applied to transactions from later periods.

## 3. Model Comparison

The project evaluated multiple machine learning algorithms, including Logistic Regression, Decision Tree, Random Forest, and XGBoost.

Selected test-set results:

| Model | Accuracy | Precision | Recall | PR-AUC |
|---|---:|---:|---:|---:|
| Random Forest | 0.99 | 0.08 | 0.29 | 0.24 |
| XGBoost | 0.95 | 0.02 | 0.42 | 0.16 |
| Decision Tree | — | — | 0.71 | 0.14 |

The table highlights an important trade-off: a model with higher recall does not necessarily achieve higher precision or PR-AUC.

## 4. Investigation Capacity Analysis

An additional evaluation examined how many fraudulent transactions each model could identify when investigation resources were limited to reviewing the top 100 ranked transactions.

| Model | Fraud cases identified | Recall within top-100 review |
|---|---:|---:|
| Decision Tree | 38 | 29.46% |
| XGBoost | 19 | 14.73% |
| Random Forest | 17 | 13.18% |

The Decision Tree performed best in this particular top-100 investigation-capacity comparison.

This demonstrates why model selection should consider operational requirements and investigation capacity, rather than relying exclusively on conventional classification metrics.

## 5. Deployed Model

The deployed Streamlit application uses the final XGBoost pipeline.

The application generates model-based transaction risk scores and ranks transactions to support investigation prioritization.

The deployed XGBoost model should not be interpreted as the best-performing model across every evaluation metric. Its selection represents the implementation choice for this portfolio prototype.

## 6. Business Interpretation

The findings demonstrate several practical considerations:

- Severe class imbalance requires evaluation metrics beyond accuracy.
- Recall and precision represent different operational priorities.
- Investigation capacity can materially influence model selection.
- Ranking transactions can support more structured allocation of review resources.
- Human investigation remains essential before any transaction is classified as fraudulent.

## 7. Limitations

- The dataset is synthetic PaySim data.
- Results are specific to the dataset and evaluation design.
- The model has not been validated using real financial institution data.
- The risk scores are not calibrated fraud probabilities.
- The reported results do not establish production-level performance.

Further validation, feature development, calibration, and monitoring would be required before operational deployment in a financial institution.

## 8. Conclusion

This project demonstrates an end-to-end approach to financial transaction risk analytics, combining machine learning evaluation with investigation-capacity considerations.

It highlights the importance of connecting technical model performance with practical business requirements and operational decision-making.
