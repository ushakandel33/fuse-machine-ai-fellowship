# Customer Churn Risk & Customer Lifetime Value

An end-to-end machine learning project for predicting customer churn and estimating customer lifetime value using interpretable linear models.

Developed as part of the **FUSE Machine AI Fellowship**.

---

## Overview

Customer churn is one of the most important challenges for subscription-based businesses.

The goal of this project is not only to predict **which customers are likely to churn**, but also to estimate their potential **customer lifetime value (CLV)** so that retention teams can prioritize customers based on potential business impact.

The project explores:

- Exploratory data analysis
- Data cleaning and preprocessing
- Categorical feature encoding
- Logistic regression for churn prediction
- Linear and regularized regression for tenure prediction
- Customer Lifetime Value estimation
- Cross-validation
- Learning curves
- Model interpretability
- Data leakage detection
- Threshold selection under a business constraint
- Final evaluation on a completely held-out test set
- Production model card and monitoring strategy

---

## Business Problem

A retention team has limited capacity and can contact only **200 customers per week**.

A simple churn model answers:

> "Who is likely to churn?"

This project goes one step further:

> "Who is likely to churn, and which customers represent the greatest potential value?"

This enables **revenue-weighted retention prioritization**.

---

## Dataset

The project uses a Telco Customer Churn dataset containing customer demographic, service, contract, billing, and churn information.

Key variables include:

- `tenure`
- `MonthlyCharges`
- `TotalCharges`
- `Contract`
- `PaymentMethod`
- `InternetService`
- `TechSupport`
- `OnlineSecurity`
- `PaperlessBilling`
- `Churn`

The dataset is included as:

```text
telco_churn.csv
