# app.py
import streamlit as st
from interview_core import generate_questions, evaluate_answer
from utils import export_session_json

st.set_page_config(page_title="Interview Chatbot", layout="wide")
st.title("💬 Interview Preparation Bot")

# ------------------ Session State ------------------
if "questions" not in st.session_state:
    st.session_state.questions = []
if "answers" not in st.session_state:
    st.session_state.answers = []

# ------------------ User Inputs ------------------
role = st.selectbox("Select Role", ["Software Engineer", "Data Analyst", "Product Manager"])
domain = st.selectbox("Select Domain", ["Frontend", "Backend", "Machine Learning", "System Design"])
mode = st.radio("Interview Mode", ["technical", "behavioral"])
n_questions = st.number_input("Number of Questions", min_value=1, max_value=10, value=3, step=1)

# ------------------ Generate Questions ------------------
if st.button("Generate Questions"):
    st.session_state.questions = generate_questions(role, domain, mode, num_questions=n_questions)
    st.session_state.answers = []

# ------------------ Display Questions ------------------
for q in st.session_state.questions:
    q_id = q.get("id", "?")
    q_text = q.get("text", f"Question {q_id}")  # fallback text
    answer = st.text_area(f"Q{q_id}: {q_text}", key=f"answer_{q_id}")

    if st.button(f"Submit Q{q_id}", key=f"submit_{q_id}"):
        fb = evaluate_answer(answer, role, mode)
        st.session_state.answers.append({
            "id": q_id,
            "question": q_text,
            "answer": answer,
            "feedback": fb
        })
        st.success(f"Feedback: {fb.get('feedback', fb)} | Score: {fb.get('score', 'N/A')}")

# ------------------ Export Session ------------------
if st.session_state.answers:
    if st.button("Export Session JSON"):
        export_session_json(st.session_state.answers)
        st.success("Session exported as session.json")
