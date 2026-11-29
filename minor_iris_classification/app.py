"""Iris species classification with five classifier algorithms from the notes."""
import pandas as pd
import streamlit as st
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

st.set_page_config(page_title="Iris Species Classifier", page_icon="🌸", layout="wide")
st.title("🌸 Iris Species Classification")
st.caption("Minor project • classify Iris flowers from four measurements and compare the five classification algorithms in your notes.")
iris=load_iris(as_frame=True)
X=iris.data; y=iris.target
X.columns=[c.replace(" (cm)","") for c in X.columns]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
models={"Logistic Regression":LogisticRegression(max_iter=1000),"Decision Tree":DecisionTreeClassifier(max_depth=4,random_state=42),"Random Forest":RandomForestClassifier(n_estimators=150,random_state=42),"Naive Bayes":GaussianNB(),"SVM":SVC(kernel="rbf",probability=True,random_state=42)}
scores={}; fitted={}
for name,model in models.items():
    pipe=make_pipeline(StandardScaler(),model).fit(X_train,y_train)
    fitted[name]=pipe; scores[name]=accuracy_score(y_test,pipe.predict(X_test))
with st.expander("About the dataset"):
    st.write("The built-in Iris dataset has 150 flower samples, four measurements, and three species. It loads from scikit-learn, so no external download is needed.")
    st.dataframe(iris.frame.head(10),use_container_width=True)
st.subheader("Classifier comparison")
st.dataframe(pd.DataFrame([{"Algorithm":n,"Accuracy":v} for n,v in scores.items()]).sort_values("Accuracy",ascending=False).style.format({"Accuracy":"{:.1%}"}),hide_index=True,use_container_width=True)
st.caption("Evaluation uses an 80/20 stratified holdout split. The small, clean benchmark dataset may not represent field performance.")
st.subheader("Classify a flower")
cols=st.columns(4)
defaults=[5.1,3.5,1.4,.2]
values=[cols[i].number_input(label,0.0,10.0,defaults[i],.1) for i,label in enumerate(X.columns)]
name=st.selectbox("Classifier",list(models))
if st.button("Predict species",type="primary"):
    pred=int(fitted[name].predict(pd.DataFrame([values],columns=X.columns))[0])
    probs=fitted[name].predict_proba(pd.DataFrame([values],columns=X.columns))[0]
    st.success(f"Predicted species: {iris.target_names[pred].title()}")
    st.write("Class probabilities")
    st.bar_chart(pd.Series(probs,index=iris.target_names))
with st.expander("Show selected classifier report"):
    st.code(classification_report(y_test,fitted[name].predict(X_test),target_names=iris.target_names,zero_division=0))
