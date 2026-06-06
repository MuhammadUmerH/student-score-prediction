import streamlit as st
import pandas as pd
import joblib

# --------------------------
# Page Config
# --------------------------

st.set_page_config(
    page_title="Student Score Prediction",
    page_icon="🎓",
    layout="wide"
)

# --------------------------
# Custom CSS
# --------------------------

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.big-title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#1f77b4;
}

.sub-title {
    text-align:center;
    font-size:18px;
    color:gray;
    margin-bottom:30px;
}

.metric-box {
    background-color:#f5f7fa;
    padding:20px;
    border-radius:15px;
}

.prediction-box {
    background-color:#e8f5e9;
    padding:25px;
    border-radius:15px;
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# --------------------------
# Load Model
# --------------------------

model = joblib.load("models/linear_regression.pkl")

# --------------------------
# Header
# --------------------------

st.markdown(
    '<p class="big-title">🎓 Student Performance Predictor</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Predict Final Exam Scores Using Machine Learning</p>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------
# Input Section
# --------------------------

st.subheader("📚 Student Information")

col1, col2 = st.columns(2)

with col1:

    attendance = st.slider(
        "Attendance (%)",
        0,
        100,
        85
    )

    midterm = st.slider(
        "Midterm Score",
        0,
        100,
        75
    )

    projects = st.slider(
        "Projects Score",
        0,
        100,
        80
    )

    assignments = st.slider(
        "Assignments Average",
        0,
        100,
        78
    )

with col2:

    quizzes = st.slider(
        "Quizzes Average",
        0,
        100,
        82
    )

    study_hours = st.slider(
        "Study Hours Per Week",
        0,
        40,
        12
    )

    stress = st.slider(
        "Stress Level (1-10)",
        1,
        10,
        5
    )

    sleep = st.slider(
        "Sleep Hours Per Night",
        1,
        12,
        7
    )

st.divider()

# --------------------------
# Prediction Button
# --------------------------

if st.button(
    "🚀 Predict Final Score",
    use_container_width=True
):

    student_data = pd.DataFrame({
        "Attendance (%)": [attendance],
        "Midterm_Score": [midterm],
        "Projects_Score": [projects],
        "Assignments_Avg": [assignments],
        "Quizzes_Avg": [quizzes],
        "Study_Hours_per_Week": [study_hours],
        "Stress_Level (1-10)": [stress],
        "Sleep_Hours_per_Night": [sleep]
    })

    prediction = model.predict(student_data)[0]

    prediction = round(prediction, 2)

    # Grade Logic

    if prediction >= 90:
        grade = "A+"
    elif prediction >= 80:
        grade = "A"
    elif prediction >= 70:
        grade = "B"
    elif prediction >= 60:
        grade = "C"
    elif prediction >= 50:
        grade = "D"
    else:
        grade = "F"

    st.success("Prediction Completed")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="Predicted Final Score",
            value=f"{prediction}"
        )

    with col2:
        st.metric(
            label="Expected Grade",
            value=grade
        )

    st.divider()

    st.markdown(
        f"""
        <div class="prediction-box">
            <h2>Predicted Score: {prediction}</h2>
            <h3>Expected Grade: {grade}</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------
# Footer
# --------------------------

st.divider()

st.caption(
    "Built with Python, Scikit-Learn, Linear Regression, and Streamlit"
)