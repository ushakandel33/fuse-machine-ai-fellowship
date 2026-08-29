# Bayesian Probabilistic Modeling & Inference

A practical exploration of **Bayesian inference, probabilistic graphical models, Gaussian processes, and MCMC** applied to customer churn and time-series data.

This project was developed as part of the **FUSE Machine AI Fellowship 2026**.

---

## Overview

Traditional machine learning often produces a single prediction or parameter estimate. Probabilistic modeling goes further by representing **uncertainty explicitly**.

This project explores how different probabilistic approaches can be used to:

* Estimate uncertain parameters using **MLE, MAP, and Bayesian inference**
* Update beliefs as new observations arrive
* Model categorical uncertainty with **Dirichlet-Multinomial distributions**
* Capture correlations using **multivariate Gaussian distributions**
* Represent dependencies with **Bayesian Networks and Markov Random Fields**
* Model nonlinear time-series patterns with **Gaussian Process Regression**
* Perform Bayesian logistic regression using **MCMC / NUTS**
* Quantify uncertainty using **posterior distributions, HDIs, and convergence diagnostics**

---

## What I Explored

### 1. MLE, MAP & Full Bayesian Inference

Compared three approaches to estimating customer churn probabilities:

* Maximum Likelihood Estimation (MLE)
* Maximum A Posteriori estimation (MAP)
* Full Bayesian posterior inference

The experiments demonstrate how the influence of a prior decreases as the amount of observed data increases.

---

### 2. Sequential Bayesian Updating

Implemented sequential Bayesian updating to demonstrate how posterior beliefs evolve as additional observations become available.

Also explored:

* Beta-Binomial updating
* Decision boundaries based on posterior probability
* Dirichlet-Multinomial modeling
* Marginal Beta posterior distributions

This demonstrates why Bayesian methods are particularly useful when working with **small datasets or rare categories**.

---

### 3. Multivariate Gaussian Modeling

Used multivariate Gaussian distributions to study relationships between customer features.

Topics explored:

* Mean vectors
* Covariance matrices
* Correlated features
* Confidence ellipses
* Conditional Gaussian distributions
* Covariance matrix condition numbers
* Marginalisation

A key finding was the strong relationship between **tenure, MonthlyCharges, and TotalCharges**, which can lead to near-singularity in the covariance matrix.

---

### 4. Probabilistic Graphical Models

Built probabilistic graphical models to represent dependencies between customer attributes.

Implemented and analysed:

* Bayesian Networks
* Conditional Probability Distributions
* Forward inference
* Backward inference
* Competing DAG structures
* d-separation
* Markov Random Fields

The experiments highlight the difference between **directed probabilistic relationships** and **undirected statistical dependencies**.

---

### 5. Gaussian Process Regression

Applied **Gaussian Process Regression** to the Mauna Loa CO₂ dataset.

Explored:

* Kernel design
* Kernel composition
* Predictive mean
* Predictive uncertainty
* Credible intervals
* Missing-data gaps
* Extrapolation behaviour

A major insight was that Gaussian Processes explicitly represent increasing uncertainty when predictions move away from observed data.

---

### 6. Bayesian Logistic Regression with MCMC

Built a Bayesian logistic regression model for customer churn using **PyMC** and **NUTS sampling**.

The analysis included:

* Feature scaling
* Prior specification
* MCMC sampling
* Convergence diagnostics
* R̂
* Effective Sample Size (ESS)
* Prior sensitivity analysis
* Posterior distributions
* Highest Density Intervals (HDIs)
* Comparison with frequentist logistic regression

This demonstrates how Bayesian logistic regression can provide not only parameter estimates, but also a distribution representing uncertainty around those estimates.

---

## Key Insights

### Bayesian inference vs MLE

With small datasets, the prior can meaningfully influence the posterior estimate. As the sample size grows, the likelihood increasingly dominates the prior and the Bayesian estimate approaches the MLE.

### Uncertainty matters

A single prediction can hide substantial uncertainty. Posterior distributions and credible intervals provide a more informative picture for decision-making.

### Trees cannot extrapolate

Tree-based regressors are bounded by the target values observed during training. Gaussian Processes, in contrast, provide an explicit uncertainty estimate as they move into regions without observations.

### Correlation matters

The covariance structure of multiple features can reveal relationships that are invisible when analysing each feature independently.

### Model structure matters

Bayesian Networks encode directed dependencies and can support reasoning in different directions, while Markov Random Fields represent undirected statistical relationships without making causal claims.

---

## Technologies

* Python
* NumPy
* Pandas
* SciPy
* Matplotlib
* scikit-learn
* PyMC
* pgmpy
* Jupyter Notebook
* Gaussian Processes
* Bayesian Inference
* MCMC / NUTS

---

## Project Structure

```text
06-bayesian-probabilistic-modeling/
│
├── bayesian-probabilistic-modeling.ipynb
├── telco_bayes_lr_v1.pkl
└── README.md
```

### Main notebook

`bayesian-probabilistic-modeling.ipynb`

Contains the complete implementation, experiments, visualisations, self-checks, and written reflections.

### Saved Bayesian model

`telco_bayes_lr_v1.pkl`

Saved PyMC inference data from the Bayesian logistic regression experiment.

---

## Datasets

### Telco Customer Churn

Used throughout the customer-churn experiments involving:

* Bayesian estimation
* Multivariate Gaussian modeling
* Bayesian Networks
* Bayesian logistic regression

### Mauna Loa CO₂

Used for the Gaussian Process Regression experiments to study:

* Time-series structure
* Missing observations
* Predictive uncertainty
* Extrapolation

---

## Learning Outcomes

Through this project, I developed practical experience with:

* Bayesian reasoning
* Prior and posterior distributions
* Probabilistic parameter estimation
* Sequential inference
* Multivariate probability distributions
* Graphical models
* Gaussian Processes
* MCMC sampling
* Bayesian model diagnostics
* Uncertainty-aware machine learning

The project reinforced an important principle:

> **A good model should not only tell us what it predicts, but also how uncertain that prediction is.**

---

## Fellowship

Developed as part of the **FUSE Machine AI Fellowship 2026**.
