# Student Performance Prediction (Minor Project)

An interactive classroom demo aligned with the notes: Linear Regression estimates a numeric score; Logistic Regression, Decision Tree, Random Forest, Naive Bayes, and SVM classify Pass / At risk. The app compares models on a held-out split and accepts a student profile.

## Run

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

On first launch, `student_data.csv` is generated locally with a fixed random seed. It is synthetic demonstration data, not real student records. The app writes no personal profile data. Features: study hours, attendance, previous/assignment/internal marks, and study support. Target: synthetic final score and Pass (40+) / At risk.

## Algorithms and evaluation

- Linear Regression: MAE and R² for numeric score estimation.
- Logistic Regression, Decision Tree, Random Forest, Gaussian Naive Bayes, SVM: accuracy comparison and a classification report.
- An 80/20 stratified holdout split is used. Synthetic-data results are illustrative, not evidence of real-world performance.

## Libraries

Python, pandas, NumPy, scikit-learn, Streamlit. Matplotlib is listed for optional future charts.
