# Iris Species Classification (Minor Project)

Interactive Iris classifier based on the notebook's Iris, pandas, scikit-learn, and plotting examples. It compares Logistic Regression, Decision Tree, Random Forest, Naive Bayes, and SVM, then predicts a species from four measurements. Linear Regression is not included because species is a categorical target; the student project demonstrates the notes' Linear Regression formula for numeric score prediction.

## Run

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The 150-row Iris dataset ships inside scikit-learn; no Kaggle download is required. Evaluation uses a stratified 80/20 split and is for learning, not production.

## Libraries

Python, pandas, NumPy, scikit-learn, Streamlit. Matplotlib is listed for optional chart customization.
