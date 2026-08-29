# Customer Market Segmentation

Unsupervised learning project that segments retail customers based on purchasing behavior using **RFM analysis and clustering algorithms**.

## Overview

This project analyzes the **Online Retail II** dataset to identify meaningful customer segments based on:

* **Recency** — how recently a customer purchased
* **Frequency** — how often they purchased
* **Monetary** — how much they spent
* Average basket value
* Product diversity

## Clustering Methods

Three clustering approaches were compared:

* **K-Means**
* **Hierarchical Clustering (Ward)**
* **DBSCAN**

The final models were evaluated using Silhouette Score, Davies-Bouldin Index, and Calinski-Harabasz Index.

### Results

| Method       | Clusters | Silhouette |
| ------------ | -------: | ---------: |
| K-Means      |        4 |     0.3789 |
| Hierarchical |        4 |     0.3402 |
| DBSCAN       |        4 | **0.6720** |

DBSCAN produced the strongest separation according to the validation metrics and also identified a small group of high-value customers as density-based outliers.

An optional **HDBSCAN** experiment was also performed to explore clustering with varying densities.

## Key Insights

The analysis identified distinct customer behaviors including:

* High-value, frequent customers
* Regular customers
* Low-frequency customers
* Inactive/lapsed customers
* Sparse high-value customers identified by DBSCAN as potential VIPs

## Tech Stack

**Python · Pandas · NumPy · Scikit-learn · SciPy · Seaborn · Matplotlib · HDBSCAN · Jupyter Notebook**

## Dataset

**Online Retail II — UCI Machine Learning Repository**

## Project Structure

```text
07-customer-market-segmentation/
├── customer-market-segmentation.ipynb
└── README.md
```
