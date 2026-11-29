# Two Minor Data Science Projects

These projects follow the handwritten notes. The six listed methods are machine-learning algorithms (not all are literally formulas), and they are demonstrated across the two projects.

## Projects

1. [Student Performance Prediction](minor_student_performance/README.md): estimates a numeric score with Linear Regression and predicts Pass / At risk with Logistic Regression, Decision Tree, Random Forest, Naive Bayes, and SVM.
2. [Iris Species Classification](minor_iris_classification/README.md): compares Logistic Regression, Decision Tree, Random Forest, Naive Bayes, and SVM on the built-in Iris dataset.

## Six methods in brief

- **Linear Regression:** `ŷ = β₀ + β₁x₁ + … + βₚxₚ`; fits coefficients by minimizing squared error.
- **Logistic Regression:** `P(y=1|x) = 1 / (1 + e⁻ᶻ)`, where `z = β₀ + βᵀx`.
- **Decision Tree:** chooses splits that reduce impurity; Gini impurity is `G = 1 − Σₖ pₖ²`.
- **Random Forest:** combines many trees; classification uses the majority vote of tree predictions.
- **Naive Bayes:** `P(C|x) ∝ P(C) × Πᵢ P(xᵢ|C)` under the conditional-independence assumption.
- **Support Vector Machine:** selects a separating boundary that maximizes the margin between classes.

## Libraries

Both projects use Python, pandas, NumPy, scikit-learn, Streamlit, and Matplotlib. Install per project with `python -m pip install -r requirements.txt` from that project's folder, then launch with `streamlit run app.py`. Each folder has full Windows setup commands.

The machine learning stack was installed into a portable Python 3.13 workspace environment for this session. The computer's default Python is a 3.15 prerelease and its NumPy wheel failed to import; use a stable Python 3.13 or 3.14 when setting up these projects. The project folders remain clean for GitHub. The student project generates synthetic data on first launch. Do not present it as collected student data.
