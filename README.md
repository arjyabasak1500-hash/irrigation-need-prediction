# Irrigation Need Prediction
### Machine Learning-Based Smart Agriculture Prediction System

A Machine Learning project focused on predicting the irrigation requirements of agricultural fields using soil, crop, weather, and farm-management features.

The system classifies irrigation requirements into three categories:

- **Low**
- **Medium**
- **High**

The project uses Python and Scikit-learn to build a classification pipeline that analyzes agricultural data and predicts the irrigation needs of a field.

---

## Project Overview

This project implements a Machine Learning-based irrigation prediction system using the Kaggle Playground Series S6E4 dataset.

The system uses a Histogram-Based Gradient Boosting Classifier to predict the `Irrigation_Need` target variable.

The complete workflow includes dataset loading, data exploration, feature identification, preprocessing, model training, validation, performance evaluation, and test-data prediction.

The primary objective is to demonstrate how Machine Learning can support smart agriculture and data-driven irrigation management.

## Objectives

- Understand practical applications of Machine Learning in agriculture.
- Analyze and explore agricultural datasets.
- Perform data preprocessing and feature identification.
- Handle numerical and categorical features.
- Apply categorical feature encoding.
- Train a multi-class Machine Learning classification model.
- Evaluate model performance using classification metrics.
- Generate predictions for unseen test data.
- Create a Kaggle-compatible submission file.
- Save the trained Machine Learning pipeline for future use.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| OrdinalEncoder | Categorical feature encoding |
| HistGradientBoostingClassifier | Classification algorithm |
| Joblib | Model serialization |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project hosting |

## Dataset Information

**Dataset Name:** Kaggle Playground Series S6E4

The project uses agricultural data to predict irrigation requirements.

### Dataset Files

| File | Description |
|---|---|
| `train.csv` | Training dataset |
| `test.csv` | Test dataset |
| `sample_submission.csv` | Sample submission format |

**Training Dataset Shape:** 630,000 rows and 21 columns.

**Target Variable:** `Irrigation_Need`

### Target Categories

The target variable contains three classification categories:

1. Low
2. Medium
3. High

### Dataset Features

The dataset contains:

- 11 numerical features.
- 8 categorical features.
- 1 target variable.
- An ID column, which is excluded from model features when present.

The dataset files are not included in this GitHub repository because of their large size (approximately 113 MB combined).

They should be downloaded from the Kaggle competition and placed inside the local `data/` directory.

## Data Preprocessing

The following preprocessing operations are implemented:

1. Loading the training dataset.
2. Separating input features and target variable.
3. Removing the `id` column from model features when present.
4. Identifying numerical and categorical features.
5. Performing stratified training and validation splitting.
6. Encoding categorical variables using `OrdinalEncoder`.
7. Handling previously unseen categorical values safely.
8. Preparing the processed features for model training.

### Data Splitting

| Parameter | Value |
|---|---|
| Training Data | 80% |
| Validation Data | 20% |
| Split Strategy | Stratified |
| Random State | 42 |

## Machine Learning Algorithm

### Histogram-Based Gradient Boosting Classifier

The project uses Scikit-learn's `HistGradientBoostingClassifier` for multi-class classification.

This algorithm builds an ensemble of decision trees using gradient boosting and histogram-based feature processing.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | HistGradientBoostingClassifier |
| Maximum Iterations | 250 |
| Learning Rate | 0.08 |
| Class Weight | Balanced |
| Random State | 42 |

### Model Pipeline

The Machine Learning pipeline consists of:

1. Categorical feature preprocessing using `OrdinalEncoder`.
2. Handling unknown categorical values.
3. Histogram-Based Gradient Boosting classification.
4. Multi-class irrigation requirement prediction.

## Model Performance

The project includes the validation results from the original notebook run and a subsequent local training-script run.

### Original Notebook Results

**Validation Accuracy: 98.26%**

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| High | 0.88 | 0.95 | 0.92 |
| Low | 0.99 | 0.99 | 0.99 |
| Medium | 0.99 | 0.97 | 0.98 |

### Subsequent Local Training Run

**Validation Accuracy: 98.40%**

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| High | 0.90 | 0.95 | 0.92 |
| Low | 0.99 | 0.99 | 0.99 |
| Medium | 0.99 | 0.97 | 0.98 |

### Evaluation Metrics

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Classification Report

**Note:** The two accuracy values represent separate runs. Performance may vary depending on the execution environment and dataset.

## Model Saving

The trained Machine Learning pipeline is saved using Joblib.

**Saved Model:**

`models/irrigation_model.joblib`

The saved pipeline contains the fitted preprocessing and classification components.

## Prediction and Submission Generation

The project supports prediction on an unseen Kaggle test dataset.

When `test.csv` is available, the script generates:

`outputs/submission.csv`

### Expected Submission Format

```csv
id,Irrigation_Need
...
```

The submission file contains the test dataset IDs and their corresponding predicted irrigation categories.

## Project Structure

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

Generated model files, prediction outputs, and large CSV datasets are excluded from GitHub through `.gitignore`.

## How to Run

### 1. Clone the Repository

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

### 4. Activate the Virtual Environment

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Download the Dataset

Download `train.csv` and `test.csv` from the Kaggle Playground Series S6E4 competition.

Place the files inside the `data/` directory:

```text
data/
├── train.csv
└── test.csv
```

### 7. Train the Model

Run the following command from the project root:

```bash
python src/train.py --data-dir data --output-dir outputs
```

The script performs the following operations:

1. Loads the training dataset.
2. Splits the dataset into training and validation sets.
3. Preprocesses the features.
4. Trains the classification model.
5. Prints validation accuracy.
6. Displays the classification report.
7. Saves the trained model.
8. Generates `submission.csv` when test data is available.

The script can also automatically search Kaggle input directories when executed in a Kaggle notebook environment.

## GitHub Repository

**Repository Name:** irrigation-need-prediction

**Visibility:** Public

**GitHub Link:**

https://github.com/arjyabasak1500-hash/irrigation-need-prediction

## Important Notes

- The project is based on the Kaggle Playground Series S6E4 dataset.
- Dataset CSV files are intentionally excluded from the GitHub repository.
- Trained model files and generated prediction files are also excluded.
- The reported accuracy values come from separate validation runs.
- Validation accuracy does not guarantee identical performance on unseen real-world agricultural data.
- This project is developed for educational and Machine Learning experimentation purposes.

## Conclusion

The Irrigation Need Prediction project demonstrates how Machine Learning can be applied to smart agriculture.

By analyzing agricultural features and applying a Histogram-Based Gradient Boosting Classifier, the system predicts irrigation requirements across three categories: Low, Medium, and High.

The project provides practical experience in data preprocessing, feature encoding, model training, classification evaluation, and prediction generation.

---

**Project Name:** Irrigation Need Prediction  
**Domain:** Machine Learning | Smart Agriculture  
**Algorithm:** Histogram-Based Gradient Boosting Classifier  
**Programming Language:** Python  
**Framework:** Scikit-learn  
**Dataset:** Kaggle Playground Series S6E4
