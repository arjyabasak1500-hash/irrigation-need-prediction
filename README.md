# Irrigation Need Prediction

Machine-learning project for predicting a field's irrigation requirement (`Low`, `Medium`, or `High`) from soil, crop, weather, and farm-management features.

The project uses a scikit-learn pipeline with:
- `OrdinalEncoder` for categorical features (unknown categories are handled safely).
- `HistGradientBoostingClassifier` for multi-class classification.
- A stratified train/validation split and classification metrics.
- Optional prediction on a Kaggle `test.csv` and creation of `submission.csv`.

## Results reported from the original run

The original notebook output supplied with this project reported **98.26% validation accuracy** on a 20% stratified validation split (`random_state=42`).

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| High | 0.88 | 0.95 | 0.92 |
| Low | 0.99 | 0.99 | 0.99 |
| Medium | 0.99 | 0.97 | 0.98 |

These are the results from the supplied run, not a guarantee that every environment or rerun will produce identical results.

## Project structure

```text
irrigation-need-prediction/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   └── train.py
├── data/
│   └── .gitkeep
├── models/
│   └── .gitkeep
└── outputs/
    └── .gitkeep
```

## Dataset

This project is based on the Kaggle Playground Series S6E4 dataset. The data files are intentionally **not included** in this GitHub repository because they are large (about 113 MB combined) and should be obtained from Kaggle.

Download `train.csv` and `test.csv` from the competition and place them in a local `data/` folder:

```text
data/
├── train.csv
└── test.csv
```

Alternatively, run the script in a Kaggle notebook environment; it searches `/kaggle/input/**/train.csv` and `/kaggle/input/**/test.csv` automatically.

## Setup

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/YOUR-USERNAME/irrigation-need-prediction.git
cd irrigation-need-prediction

python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Train and generate predictions

From the project root:

```bash
python src/train.py --data-dir data --output-dir outputs
```

The script:
1. Loads `train.csv`.
2. Splits the data into training and validation sets.
3. Fits the preprocessing/model pipeline.
4. Prints validation accuracy and a classification report.
5. If `test.csv` is present, writes `outputs/submission.csv`.
6. Saves the fitted pipeline to `models/irrigation_model.joblib`.

If the files are in a Kaggle input directory, run:

```bash
python src/train.py
```

You can also specify paths explicitly:

```bash
python src/train.py --train-path /path/to/train.csv --test-path /path/to/test.csv
```

## Target and features

- Target column: `Irrigation_Need`
- ID column: `id` (excluded from model features and retained in the submission)
- The script automatically detects numeric and categorical columns.

## Expected submission format

```csv
id,Irrigation_Need
...
```

The `id` values are taken from `test.csv` when available.

## Notes

- Do not commit Kaggle competition data unless its terms explicitly permit redistribution.
- Generated model files and prediction outputs are ignored by Git by default.
- The validation score is not a leaderboard score. Public/private leaderboard performance may differ.
- For reproducibility, the split and estimator use `random_state=42`.
