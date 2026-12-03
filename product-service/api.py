
import streamlit as st
import json
import os
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Intelligent Mutation Testing",
    page_icon="🧪",
    layout="wide"
)

# Project title
st.title("🧪 Intelligent Microservice Mutation Testing")
st.write("Mutation Testing Dashboard for Cloud-Native Applications")

# Report file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORT_FILE = os.path.join(BASE_DIR, "mutation_report.json")


# Load mutation report
def load_report():
    if not os.path.exists(REPORT_FILE):
        return None

    try:
        with open(REPORT_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return None


# Refresh button
if st.button("🔄 Refresh Dashboard"):
    st.rerun()

report = load_report()

if report is None:
    st.warning("Mutation report not found or invalid.")
    st.info("Run your mutation testing engine to generate mutation_report.json.")

else:
    # Extract results
    total = report.get("total_mutants", 0)
    killed = report.get("killed_mutants", 0)
    survived = report.get("survived_mutants", 0)
    invalid = report.get("invalid_mutants", 0)
    score = report.get("mutation_score_percent", 0)

    # Summary
    st.header("Mutation Testing Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Mutants", total)
    col2.metric("Killed Mutants", killed)
    col3.metric("Survived Mutants", survived)
    col4.metric("Invalid Mutants", invalid)

    st.divider()

    # Mutation score
    st.subheader("Mutation Score")

    st.progress(
        max(0.0, min(1.0, float(score) / 100))
    )

    st.metric("Mutation Score", f"{score}%")

    st.divider()

    # Charts
    st.subheader("Mutation Results")

    chart_data = pd.DataFrame({
        "Status": ["Killed", "Survived", "Invalid"],
        "Count": [killed, survived, invalid]
    })

    st.bar_chart(
        chart_data.set_index("Status")
    )

    st.divider()

    # Detailed results
    st.subheader("Detailed Mutation Results")

    results = report.get("results", [])

    if results:
        st.dataframe(
            pd.DataFrame(results),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No detailed mutation results available.")

    # Raw report
    with st.expander("View Raw Mutation Report"):
        st.json(report)

    st.success("Mutation testing dashboard loaded successfully.")
