import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from backend.log_parser import parse_logs
from backend.analyzer import analyze_logs
from backend.summarizer import generate_summary

st.set_page_config(page_title="AI Log Analyzer", layout="centered")

st.title("📊 AI Log Analyzer for DevOps")

uploaded_log = st.file_uploader("Upload a log file", type=["log", "txt"])

if uploaded_log:
    logs = parse_logs(uploaded_log)
    analyzed = analyze_logs(logs)
    summary = generate_summary(analyzed)

    st.subheader("🧠 Analysis Summary")
    st.write(summary)

    with st.expander("🔍 View Detailed Logs"):
        for level, entries in analyzed.items():
            st.markdown(f"### {level}")
            for e in entries:
                st.text(e)
