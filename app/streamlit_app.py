from pathlib import Path
import sys
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.model import load_model, FEATURES

st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓", layout="centered")
st.title("🎓 AI-Based Student Performance Prediction")
st.write("Enter academic and study-related details to estimate a student's final score.")
st.info("This is an educational prediction prototype. It should support learning interventions, not determine a student's worth, placement, admission or access to opportunities.")

@st.cache_resource
def get_model():
    return load_model()

try:
    model, feature_names = get_model()
except FileNotFoundError:
    st.warning("The model has not been trained. Open the VS Code terminal and run `python train_model.py`, then refresh this page.")
    st.stop()

with st.form("student_form"):
    c1, c2 = st.columns(2)
    with c1:
        study_hours = st.slider("Daily study hours", 0.0, 12.0, 4.0, 0.5)
        attendance = st.slider("Attendance (%)", 0, 100, 75)
        previous_score = st.slider("Previous exam score", 0, 100, 60)
        assignment_score = st.slider("Assignment score", 0, 100, 65)
    with c2:
        internal_score = st.slider("Internal assessment score", 0, 100, 60)
        sleep_hours = st.slider("Average sleep hours", 0.0, 12.0, 7.0, 0.5)
        participation = st.slider("Class participation (1–5)", 1, 5, 3)
    submitted = st.form_submit_button("Predict performance", type="primary", use_container_width=True)

if submitted:
    row = pd.DataFrame([{
        "study_hours": study_hours,
        "attendance": attendance,
        "previous_score": previous_score,
        "assignment_score": assignment_score,
        "internal_score": internal_score,
        "sleep_hours": sleep_hours,
        "participation": participation
    }], columns=feature_names)
    prediction = float(model.predict(row)[0])
    prediction = max(0.0, min(100.0, prediction))
    st.subheader("Prediction result")
    st.metric("Estimated final score", f"{prediction:.1f} / 100")
    if prediction >= 75:
        st.success("Estimated band: High")
    elif prediction >= 50:
        st.warning("Estimated band: Moderate")
    else:
        st.error("Estimated band: Needs support")
    st.caption("Bands are illustrative thresholds and can be changed by the institution.")
    st.write("Suggested learning actions:")
    suggestions = []
    if attendance < 75: suggestions.append("Discuss attendance barriers and create a realistic attendance plan.")
    if study_hours < 2: suggestions.append("Try a manageable daily study routine with short focused sessions.")
    if assignment_score < 50: suggestions.append("Review assignment feedback and seek help on difficult topics.")
    if internal_score < 50: suggestions.append("Arrange topic-wise revision and formative practice.")
    if not suggestions: suggestions.append("Continue the current learning routine and review progress regularly.")
    for item in suggestions:
        st.write("• " + item)

with st.expander("About the model and limitations"):
    st.write("The project uses a Random Forest regression model trained on the sample CSV. It estimates a score from the supplied features. The included dataset is synthetic and small, so its predictions and metrics are not valid evidence of real student outcomes. Use consented, representative institutional data and evaluate for bias before any practical deployment.")
