# Irrigation Need Prediction

## Machine Learning – Project Based Learning (PBL)
### (Using Machine Learning)

A Machine Learning project focused on predicting agricultural irrigation requirements using soil, crop, weather, and farm-management features. The project demonstrates how Machine Learning algorithms can analyze agricultural data and classify irrigation requirements into Low, Medium, and High categories.

---

## Academic Information

| Field | Details |
|---|---|
| University | Brainware University |
| Course | BCA (MAWT) |
| Student Name | Arjya Basak |
| Student Code | BWU/BCM/24/002 |
| Subject | Machine Learning |
| Project Type | Project Based Learning (PBL) |
| Project Topic | Machine Learning-Based Prediction System |

---

## Project Overview

This project is a Machine Learning-based agricultural prediction system developed using Python and Scikit-learn.

The system predicts the irrigation requirements of agricultural fields by analyzing different numerical and categorical features.

The project uses a Histogram-Based Gradient Boosting Classifier to classify irrigation requirements into three categories:

- Low Irrigation Requirement
- Medium Irrigation Requirement
- High Irrigation Requirement

The primary objective is to understand how Machine Learning can be applied to smart agriculture and support data-driven irrigation management.

---

## Objectives

- Understand practical applications of Machine Learning in agriculture.
- Analyze and explore agricultural datasets.
- Perform data cleaning and preprocessing.
- Identify numerical and categorical features.
- Apply feature encoding techniques.
- Train a Machine Learning classification algorithm.
- Evaluate model performance using different evaluation metrics.
- Generate predictions using trained Machine Learning models.
- Predict irrigation requirements for unseen test data.
- Generate a Kaggle-compatible submission file.
- Save the trained Machine Learning pipeline using Joblib.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- OrdinalEncoder
- HistGradientBoostingClassifier
- Joblib
- VS Code
- Git
- GitHub
- PowerShell

---

# 1. Irrigation Need Prediction

## Project Overview

A Machine Learning project focused on predicting irrigation requirements using agricultural data.

The system analyzes agricultural input features and predicts the irrigation requirement based on the `Irrigation_Need` target variable.

The prediction system classifies irrigation requirements into Low, Medium, and High categories.

## Dataset

**Dataset Name:** Kaggle Playground Series – Season 6, Episode 4 (S6E4)

**Dataset Platform:** Kaggle

**Dataset Source:** [Kaggle – Playground Series S6E4](https://www.kaggle.com/competitions/playground-series-s6e4/data)

### Dataset Description

This project uses the Kaggle Playground Series S6E4 dataset, which is designed for predicting irrigation requirements.

The dataset contains structured agricultural data with numerical and categorical features used to train a Machine Learning classification model.

The objective is to predict irrigation requirements and classify them into three categories: Low, Medium, and High.

### Dataset Files

The project uses the following CSV files:

- `train.csv` – Used for training and validation of the Machine Learning model.
- `test.csv` – Used for generating predictions on unseen data.
- `sample_submission.csv` – Provides the required format for Kaggle submission.

**Training Dataset Shape:** 630,000 rows and 21 columns.

**Target Variable:** `Irrigation_Need`

**Target Categories:**
- Low
- Medium
- High

### Dataset Features

The dataset contains:

- 11 numerical features.
- 8 categorical features.
- 1 target variable.
- An ID column when present.

The ID column is excluded from model training.

### Dataset Availability

The dataset is downloaded directly from Kaggle using the source link provided above.

Due to file size, the original CSV dataset files are not included in this GitHub repository. Users need to download the dataset from Kaggle and place the required files inside the local `data/` directory.

---

## Data Preprocessing

The following preprocessing operations are performed:

- Loading the training dataset.
- Exploring the dataset structure.
- Separating input features and target variable.
- Removing the ID column when present.
- Identifying numerical and categorical features.
- Performing stratified training and validation splitting.
- Encoding categorical features using `OrdinalEncoder`.
- Handling previously unseen categorical values.
- Preparing the features for Machine Learning model training.

## Training and Validation Split

- Training Data: 80%
- Validation Data: 20%
- Split Strategy: Stratified
- Random State: 42

---

## Machine Learning Algorithm

**Histogram-Based Gradient Boosting Classifier**

The project uses Scikit-learn's `HistGradientBoostingClassifier` for multi-class irrigation requirement classification.

### Model Configuration

| Parameter | Value |
|---|---|
| Maximum Iterations | 250 |
| Learning Rate | 0.08 |
| Class Weight | Balanced |
| Random State | 42 |

---

## Model Evaluation

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Classification Report

### Original Notebook Performance

**Validation Accuracy: 98.26%**

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| High | 0.88 | 0.95 | 0.92 |
| Low | 0.99 | 0.99 | 0.99 |
| Medium | 0.99 | 0.97 | 0.98 |

### Subsequent Local Training Performance

**Validation Accuracy: 98.40%**

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| High | 0.90 | 0.95 | 0.92 |
| Low | 0.99 | 0.99 | 0.99 |
| Medium | 0.99 | 0.97 | 0.98 |

The two results represent separate training runs.

---

## Model Saving

The trained Machine Learning pipeline is saved using Joblib.

**Saved Model:** `irrigation_model.joblib`

**Model Location:** `models/irrigation_model.joblib`

The saved pipeline contains the fitted preprocessing and classification components.

---

## Prediction and Submission Generation

The project supports prediction on an unseen Kaggle test dataset.

When `test.csv` is available, the training script generates:

**Generated File:** `submission.csv`

**Output Location:** `outputs/submission.csv`

The submission file contains test IDs and their corresponding predicted irrigation categories.

---

## Machine Learning Algorithm Summary

| Project | Algorithm |
|---|---|
| Irrigation Need Prediction | Histogram-Based Gradient Boosting Classifier |

---

## Model Evaluation Metrics

The project uses different evaluation metrics to analyze classification performance.

| Metric | Purpose |
|---|---|
| Accuracy | Measures the proportion of correct predictions. |
| Precision | Measures the correctness of positive predictions. |
| Recall | Measures how many actual cases are identified correctly. |
| F1-Score | Balances Precision and Recall. |
| Classification Report | Provides class-wise evaluation metrics. |

---

## Project Workflow

1. Dataset acquisition and loading.
2. Data exploration and analysis.
3. Feature identification.
4. Data preprocessing.
5. Separation of input features and target variable.
6. Numerical and categorical feature identification.
7. Categorical feature encoding.
8. Stratified training and validation split.
9. Machine Learning model training.
10. Model prediction.
11. Performance evaluation.
12. Classification report generation.
13. Saving the trained model.
14. Generating predictions for test data.
15. Creating the submission file.

---

## How to Run

### 1. Clone or Download the Repository

```bash
git clone https://github.com/arjyabasak1500-hash/irrigation-need-prediction.git
```

### 2. Open the Project Directory

```bash
cd irrigation-need-prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 6. Add the Dataset

Download the required Kaggle dataset from the following link:

https://www.kaggle.com/competitions/playground-series-s6e4/data

Place the downloaded CSV files inside the `data/` directory.

**Required files:**

- `train.csv`
- `test.csv` (optional)
- `sample_submission.csv` (optional)

### 7. Execute the Training Script

```bash
python src/train.py --data-dir data --output-dir outputs
```

The script automatically performs model training, validation, performance evaluation, model saving, and test-data prediction when available.

---

## Install Required Dependencies

```bash
pip install -r requirements.txt
```

---

## Dataset Requirements

- Training Dataset: `train.csv`
- Test Dataset: `test.csv` (optional)
- Sample Submission: `sample_submission.csv` (optional)

The dataset files must be placed inside the local `data/` directory.

---

## Repository Contents

```text
irrigation-need-prediction/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   └── train.py
│
├── data/
│   └── .gitkeep
│
├── models/
│   └── .gitkeep
│
└── outputs/
    └── .gitkeep
```

---

## Important Notes

- The dataset is based on Kaggle Playground Series S6E4.
- The original dataset can be downloaded from the official Kaggle competition page.
- Large CSV dataset files are not included in the GitHub repository.
- Trained model files and generated output files are excluded through `.gitignore`.
- The reported validation accuracy values represent separate training runs.
- Model performance may vary depending on the dataset and execution environment.
- Validation performance does not guarantee identical results on unseen real-world agricultural data.
- This project is developed for educational and Machine Learning experimentation purposes.

---

## Conclusion

The Irrigation Need Prediction project demonstrates the practical application of Machine Learning in smart agriculture.

By using a Histogram-Based Gradient Boosting Classifier, the system analyzes agricultural data and predicts irrigation requirements across three categories: Low, Medium, and High.

The project provides practical experience in dataset analysis, data preprocessing, feature encoding, Machine Learning model training, performance evaluation, and prediction generation.

---

## Project Information

**Developed by:** Arjya Basak

**Student Code:** BWU/BCM/24/002

**Course:** BCA (MAWT)

**University:** Brainware University

**Subject:** Machine Learning

**Project Type:** Project Based Learning (PBL)

**Project Topic:** Machine Learning-Based Prediction System

---

### Machine Learning – Project Based Learning (PBL)
