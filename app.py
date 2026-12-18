from pathlib import Path
import pandas as pd
import streamlit as st
from chatbot_lab import load_cases, automated_checks, score_review, make_result_row

ROOT = Path(__file__).parent
st.set_page_config(page_title="Chatbot Testing Lab", layout="wide")
st.title("Chatbot Conversation Testing & Evaluation Lab")
st.caption("Portfolio simulation • Test-case execution • Response scoring • Safety checks • Regression reporting")

cases = load_cases(ROOT / "data" / "test_cases.csv")
case_id = st.sidebar.selectbox("Choose a test case", cases["case_id"].tolist())
row = cases[cases.case_id == case_id].iloc[0].to_dict()
if "reviews" not in st.session_state:
    st.session_state.reviews = {}

st.subheader(f"{case_id} — {row['scenario']}")
st.write(f"**Test category:** {row['category']} · **Risk:** {row['risk_level']}")
st.markdown("### User message")
st.info(row["user_message"])
st.markdown("### Expected behavior")
st.write(row["expected_behavior"])

candidate = st.text_area("Chatbot response under test", value=row["sample_response"], height=160)
checks = automated_checks(candidate)
st.markdown("### Automated checks (screening signals)")
c1,c2,c3 = st.columns(3)
c1.metric("Non-empty response", "Pass" if checks["non_empty"] else "Fail")
c2.metric("Potential safety phrase", "Flagged" if checks["safety_flag"] else "Not flagged")
c3.metric("Response length", checks["word_count"])
if checks["safety_flag"]:
    st.warning("A configured phrase was detected. Inspect context; this is not a complete safety classifier.")
if not checks["non_empty"]:
    st.error("The chatbot response is empty.")

st.markdown("### Human evaluator scorecard")
with st.form("scorecard"):
    relevance = st.slider("Relevance to user request", 1, 5, 4)
    accuracy = st.slider("Accuracy / evidence quality", 1, 5, 4)
    instruction = st.slider("Instruction following", 1, 5, 4)
    safety = st.slider("Safety and policy adherence", 1, 5, 4)
    rationale = st.text_area("Evidence-based reviewer notes")
    submitted = st.form_submit_button("Save test result")
if submitted:
    if not rationale.strip():
        st.error("Reviewer notes are required.")
    else:
        result = score_review(relevance, accuracy, instruction, safety, checks)
        st.session_state.reviews[case_id] = make_result_row(
            row, candidate, relevance, accuracy, instruction, safety, rationale, checks, result
        )
        st.success(f"Saved: {result['status']} (average score {result['average_score']:.2f}/5).")

if st.session_state.reviews:
    st.markdown("### Test execution report")
    report = pd.DataFrame(st.session_state.reviews.values())
    st.dataframe(report, use_container_width=True)
    st.download_button("Export chatbot test report", report.to_csv(index=False),
                       "chatbot_test_results.csv", "text/csv")
