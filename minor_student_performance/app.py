"""Student performance prediction demo using the six algorithms in the notes."""
from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (accuracy_score, mean_absolute_error, r2_score,
                             confusion_matrix, classification_report)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC

ROOT = Path(__file__).parent
DATA = ROOT / "student_data.csv"
FEATURES = ["study_hours", "attendance", "previous_marks", "assignment_marks", "internal_marks", "support"]
NUM = FEATURES[:-1]
CAT = ["support"]

def load_data():
    if DATA.exists():
        return pd.read_csv(DATA)
    rng = np.random.default_rng(42)
    n = 1200
    hours = rng.uniform(0, 8, n)
    attendance = rng.uniform(45, 100, n)
    previous = rng.uniform(20, 95, n)
    assignment = rng.uniform(25, 100, n)
    internal = rng.uniform(20, 100, n)
    support = rng.choice(["Low", "Medium", "High"], n, p=[.25, .5, .25])
    support_bonus = pd.Series(support).map({"Low": -3, "Medium": 0, "High": 3}).to_numpy()
    noise = rng.normal(0, 7, n)
    score = np.clip(.24*previous + .18*attendance + 2.2*hours + .18*assignment + .2*internal + support_bonus + noise, 0, 100)
    df = pd.DataFrame({"study_hours": hours.round(1), "attendance": attendance.round(1), "previous_marks": previous.round(1), "assignment_marks": assignment.round(1), "internal_marks": internal.round(1), "support": support, "final_score": score.round(1)})
    df["result"] = np.where(df.final_score >= 40, "Pass", "At risk")
    df.to_csv(DATA, index=False)
    return df

st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓", layout="wide")
st.title("🎓 Student Performance Prediction")
st.caption("Minor project • score prediction with Linear Regression and pass risk comparison with the five classifiers in your notes.")
df = load_data()
st.info("The included dataset is generated for demonstration. Replace student_data.csv with authorized, anonymized records for a real study.")
with st.expander("Dataset preview and class distribution", expanded=False):
    st.dataframe(df.head(12), use_container_width=True)
    st.bar_chart(df.result.value_counts())

X = df[FEATURES]
y = df.result
ys = df.final_score
X_train, X_test, y_train, y_test, ys_train, ys_test = train_test_split(X, y, ys, test_size=.2, random_state=42, stratify=y)
prep = ColumnTransformer([("numeric", StandardScaler(), NUM), ("category", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CAT)])
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=150, max_depth=8, random_state=42),
    "Naive Bayes": GaussianNB(),
    "SVM": SVC(kernel="rbf", probability=True, random_state=42),
}
results, fitted = [], {}
for name, model in models.items():
    pipe = make_pipeline(prep, model)
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    fitted[name] = pipe
    results.append({"Algorithm": name, "Accuracy": accuracy_score(y_test, pred)})
reg = make_pipeline(prep, LinearRegression()).fit(X_train, ys_train)
st.subheader("Model comparison")
st.dataframe(pd.DataFrame(results).sort_values("Accuracy", ascending=False).style.format({"Accuracy":"{:.1%}"}), use_container_width=True, hide_index=True)
st.metric("Linear Regression MAE (marks)", f"{mean_absolute_error(ys_test, reg.predict(X_test)):.1f}")
st.caption(f"Linear Regression R²: {r2_score(ys_test, reg.predict(X_test)):.3f}. Classifier metrics use a held-out test split; results are for this synthetic sample.")

st.subheader("Try a student profile")
c1,c2,c3 = st.columns(3)
with c1: hours=st.slider("Study hours per day",0.0,8.0,3.0,.5); attendance=st.slider("Attendance (%)",45,100,75)
with c2: previous=st.slider("Previous marks",20,95,60); assignment=st.slider("Assignment marks",25,100,65)
with c3: internal=st.slider("Internal marks",20,100,60); support=st.selectbox("Study support",["Low","Medium","High"])
row=pd.DataFrame([dict(study_hours=hours,attendance=attendance,previous_marks=previous,assignment_marks=assignment,internal_marks=internal,support=support)])
selected=st.selectbox("Classifier",list(models))
if st.button("Predict result", type="primary"):
    prediction=fitted[selected].predict(row)[0]
    estimated=float(np.clip(reg.predict(row)[0],0,100))
    st.success(f"{prediction} • estimated final score: {estimated:.1f}/100")
    st.caption("This classroom demo is not a validated assessment tool. Use predictions to support discussion, not to label students.")
with st.expander("Show selected classifier report"):
    st.code(classification_report(y_test, fitted[selected].predict(X_test), zero_division=0))
