# Tree-Based Churn Prediction & Ensemble Learning

A practical machine learning project exploring **Decision Trees, Bagging, Random Forest, XGBoost, model evaluation, leakage-safe preprocessing, SMOTE, SHAP interpretability, model deployment, and tree-based regression** using a telecom customer churn dataset.

Developed as part of the **FUSE Machine AI Fellowship 2026**.

---

## 📌 Project Overview

This project investigates how tree-based machine learning models behave under different levels of complexity and how ensemble methods can improve generalisation.

The classification task focuses on predicting **telecom customer churn**, with particular attention to the business cost of missing customers who are likely to leave.

The project also includes a regression component that explores **Decision Tree and XGBoost regressors for predicting customer tenure** and demonstrates an important limitation of tree-based regression: their inability to extrapolate beyond the target range observed during training.

---

## 🎯 Objectives

* Understand the mathematical foundations of Decision Trees
* Implement **Gini Impurity, Shannon Entropy, and Information Gain** from scratch
* Investigate the **bias–variance trade-off**
* Understand why accuracy can be misleading for imbalanced classification
* Compare **Bagging and Random Forest**
* Investigate XGBoost regularisation and hyperparameter effects
* Design a meaningful hyperparameter search space
* Build a leakage-safe preprocessing pipeline
* Handle class imbalance using **SMOTE**
* Interpret model predictions using **SHAP**
* Serialize and reload a complete production pipeline
* Compare tree-based regression models
* Analyse learning curves and model variance
* Demonstrate the extrapolation limitation of tree regressors

---

## 🧠 Key Concepts Covered

### Decision Trees

Implemented and explored:

* Gini impurity
* Shannon entropy
* Information gain
* Tree depth
* Bias and variance
* Overfitting

An unconstrained Decision Tree produced:

```text
Train Accuracy : 99.80%
Test Accuracy  : 73.03%
Variance Gap   : 26.77 percentage points
```

The large train/test gap demonstrates the high variance of an unrestricted tree.

---

## 📊 Classification: The Accuracy Trap

The initial Decision Tree achieved approximately **73% test accuracy**, but its performance on the minority churn class was much weaker.

```text
Churn Recall    : 0.52
Churn Precision : 0.49
Churn F1-Score  : 0.51
```

The confusion matrix was:

```text
TP = 194
FP = 200
FN = 180
TN = 835
```

This demonstrates why accuracy alone can create a false sense of model performance in an imbalanced classification problem.

For a retention campaign, failing to identify actual churners can be more costly than simply maximising overall accuracy.

---

## 🌲 Bagging vs Random Forest

Both methods use bootstrap samples, but Random Forest introduces additional randomness by selecting a subset of features at each split.

| Model         |  AUROC |
| ------------- | -----: |
| Bagging       | 0.8081 |
| Random Forest | 0.8225 |

Random Forest improved AUROC by approximately **1.44 percentage points**.

The additional feature randomness reduces correlation between individual trees, allowing the ensemble to generalise better.

---

## 🚀 XGBoost Experiments

The project explored how **tree depth, learning rate, and number of estimators** influence overfitting.

Example results:

| Configuration                    | Train AUC | Test AUC |    Gap |
| -------------------------------- | --------: | -------: | -----: |
| depth=2, lr=0.1, estimators=100  |    0.8612 |   0.8444 | 0.0168 |
| depth=8, lr=0.3, estimators=100  |    0.9986 |   0.8134 | 0.1852 |
| depth=4, lr=0.05, estimators=200 |    0.8943 |   0.8440 | 0.0503 |
| depth=6, lr=0.1, estimators=150  |    0.9564 |   0.8311 | 0.1253 |

The experiments demonstrate that increasing model complexity can dramatically improve training performance while simultaneously increasing the generalisation gap.

---

## 🔎 Hyperparameter Search

A 3-fold `GridSearchCV` was used to explore:

```text
max_depth
learning_rate
n_estimators
```

The search evaluated **81 model fits**.

Best configuration:

```text
learning_rate = 0.1
max_depth     = 3
n_estimators  = 100
```

Best cross-validation F1:

```text
0.5899
```

Among the tested parameters, **learning rate showed the largest spread in mean F1**, indicating that model performance was particularly sensitive to the boosting step size.

---

## 🔧 Leakage-Safe Preprocessing

A `ColumnTransformer` was designed to handle both numerical and categorical features.

### Numerical features

```text
Median imputation
        ↓
StandardScaler
```

Median imputation was selected because it is more robust to extreme values than mean imputation.

### Categorical features

```text
Most-frequent imputation
        ↓
OneHotEncoder(handle_unknown="ignore")
```

`handle_unknown="ignore"` allows the pipeline to process previously unseen categories without failing during inference.

The preprocessing pipeline produced **45 features** after encoding.

---

## ⚖️ SMOTE & Production Pipeline

Class imbalance was addressed using **SMOTE** inside an `imbalanced-learn` pipeline.

The final architecture was:

```text
Raw Customer Data
        ↓
ColumnTransformer
        ↓
SMOTE
        ↓
Random Forest
        ↓
Churn Prediction
```

Keeping SMOTE inside the pipeline ensures that synthetic samples are generated during model training rather than contaminating the evaluation data.

---

## 🏆 Final Churn Pipeline

The production-style Random Forest pipeline achieved:

```text
AUROC            : 0.8146
Churn F1-Score   : 0.56
Churn Recall     : 0.55
Accuracy         : 0.77
```

The model improved the initial tree's overall performance while providing better handling of the minority churn class.

---

## 🔬 Model Interpretability with SHAP

SHAP was used to explain both **global feature importance** and **individual customer predictions**.

### Top 3 Predictive Features

| Rank | Feature                   | Interpretation                                               |
| ---- | ------------------------- | ------------------------------------------------------------ |
| 1    | `Contract_Month-to-month` | Higher presence strongly increases churn risk                |
| 2    | `tenure`                  | Lower tenure is associated with higher churn risk            |
| 3    | `OnlineSecurity_No`       | Lack of online security is associated with higher churn risk |

These explanations can help a retention team identify customers who may benefit from targeted interventions.

A SHAP waterfall plot was also generated for an individual **true-positive churn prediction** to demonstrate local model interpretability.

---

## 💾 Model Serialization

The complete preprocessing + SMOTE + Random Forest pipeline was serialized using `joblib`:

```text
telco_churn_v1.joblib
```

The pipeline was deleted from memory and successfully reloaded to verify that the trained model could be restored for inference.

This demonstrates the importance of saving the **entire preprocessing and prediction workflow**, rather than only the estimator.

---

## 📋 Model Card

### Purpose

Predict whether a telecom customer is likely to churn so that a retention team can proactively intervene.

### Architecture

```text
Median Imputation
        +
StandardScaler
        +
OneHotEncoder
        ↓
ColumnTransformer
        ↓
SMOTE
        ↓
RandomForestClassifier
```

### Known Limitations

* The dataset is moderately imbalanced.
* Classification thresholds may need tuning depending on the business cost of false positives versus false negatives.
* Customer behaviour can change over time, causing concept drift.
* Tree-based regression models cannot reliably extrapolate beyond the target range represented in their training data.

### Retraining Policy

The model should be monitored continuously and retrained when performance deteriorates, particularly if:

```text
AUROC < 0.75
OR
Churn Recall < 0.50
```

Retraining is also appropriate after major changes to products, contracts, or customer behaviour.

---

# 📈 Regression with Tree Models

The second part of the project investigates tree-based regression for predicting **customer tenure**.

`Churn`, `TotalCharges`, and `tenure` itself were excluded from the regression features to avoid target leakage and future-information leakage.

### Decision Tree Regressor

```text
RMSE : 20.56 months
MAE  : 15.12 months
R²   : 0.328
```

The unrestricted tree showed substantial prediction error and poor generalisation.

### Regularised XGBoost Regressor

```text
RMSE : 14.41 months
MAE  : 11.37 months
R²   : 0.670
```

XGBoost substantially improved all three regression metrics compared with the unconstrained Decision Tree.

---

## 📉 Learning Curves

Learning curves were used to compare the training and validation behaviour of:

* Unpruned Decision Tree
* Regularised XGBoost

The unpruned Decision Tree showed a much larger training/validation gap, demonstrating high variance.

XGBoost produced a smaller gap and better validation performance, showing stronger generalisation.

---

## 🚫 Tree Regression and Extrapolation

The project also demonstrates an important structural limitation of tree regressors.

A tree makes predictions using values stored in its leaf nodes. For regression, these predictions are based on the training targets reaching each leaf.

Therefore, a tree cannot naturally extrapolate to target values outside the range represented by its training data.

This is especially important when considering applications such as predicting customer lifetime value for a new premium tier whose values are substantially higher than anything represented in the training dataset.

---

## 🛠️ Tech Stack

* **Python**
* **NumPy**
* **Pandas**
* **Scikit-learn**
* **XGBoost**
* **imbalanced-learn**
* **SHAP**
* **Matplotlib**
* **Joblib**
* **Jupyter Notebook**

---

## 📁 Project Structure

```text
05-tree-based-churn-prediction/
│
├── tree-based-churn-prediction.ipynb
└── README.md
```

---

## 💡 Key Takeaways

This project demonstrates that strong machine learning is not simply about choosing a powerful model.

The experiments show the importance of:

* Controlling tree complexity
* Evaluating minority-class performance
* Reducing ensemble correlation
* Regularising boosting models
* Preventing preprocessing and sampling leakage
* Using explainability tools such as SHAP
* Saving the complete inference pipeline
* Understanding model limitations before deployment

The regression experiments further demonstrate that **better generalisation and stronger predictive performance do not eliminate structural limitations such as the inability of tree regressors to extrapolate beyond their training target range.**

---

## 🎓 Fellowship

**FUSE Machine AI Fellowship 2026**

Week 5 — Tree-Based Models & Ensembles
