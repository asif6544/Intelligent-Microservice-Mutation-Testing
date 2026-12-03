
import streamlit as st
import subprocess
import sys
import json
from pathlib import Path
import pandas as pd

# Project configuration
BASE_DIR = Path(__file__).resolve().parent
ENGINE_FILE = BASE_DIR / "mutation_engine.py"
REPORT_FILE = BASE_DIR / "mutation_report.json"

st.set_page_config(
    page_title="Intelligent Mutation Testing",
    page_icon="🧪",
    layout="wide"
)

# Dashboard heading
st.title("🧪 Intelligent Microservice Mutation Testing")
st.caption("Cloud-Native Application Testing Dashboard")

st.divider()

# Run mutation testing
st.header("Run Mutation Testing")

if st.button("▶ Run Mutation Testing", type="primary"):

    if not ENGINE_FILE.exists():
        st.error("mutation_engine.py not found!")
    else:
        with st.spinner("Generating and testing mutants..."):

            result = subprocess.run(
                [sys.executable, str(ENGINE_FILE)],
                cwd=str(BASE_DIR),
                capture_output=True,
                text=True,
                timeout=180
            )

        if result.returncode == 0:
            st.success("Mutation testing completed!")

            with st.expander("Execution Logs"):
                st.code(result.stdout)

        else:
            st.error("Mutation testing failed!")

            with st.expander("Error Details"):
                st.code(result.stdout + "\n" + result.stderr)

# Load report
st.divider()
st.header("Mutation Testing Results")

if REPORT_FILE.exists():

    try:
        with open(REPORT_FILE, "r", encoding="utf-8") as file:
            report = json.load(file)

        total = report.get("total_mutants", 0)
        killed = report.get("killed_mutants", 0)
        survived = report.get("survived_mutants", 0)
        invalid = report.get("invalid_mutants", 0)
        score = report.get("mutation_score_percent", 0)

        # Metric cards
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Mutants", total)
        col2.metric("Killed", killed)
        col3.metric("Survived", survived)
        col4.metric("Invalid", invalid)

        st.divider()

        # Mutation score
        st.subheader("Mutation Score")

        st.progress(
            max(0.0, min(1.0, float(score) / 100))
        )

        st.metric("Mutation Score", f"{score}%")

        st.divider()

        # Results chart
        st.subheader("Mutation Results Chart")

        chart_data = pd.DataFrame({
            "Status": ["Killed", "Survived", "Invalid"],
            "Mutants": [killed, survived, invalid]
        })

        st.bar_chart(
            chart_data.set_index("Status")
        )

        st.divider()

        # Detailed results
        st.subheader("Individual Mutant Results")

        results = report.get("results", [])

        if results:
            df = pd.DataFrame(results)

            display_columns = [
                column for column in
                ["mutant_id", "operator", "change", "status"]
                if column in df.columns
            ]

            st.dataframe(
                df[display_columns],
                use_container_width=True,
                hide_index=True
            )

            # Show individual test output
            with st.expander("View Detailed Test Logs"):
                st.json(results)

        else:
            st.info("No mutant results available.")

        with st.expander("View Complete JSON Report"):
            st.json(report)

    except (json.JSONDecodeError, OSError, ValueError) as error:
        st.error(f"Unable to read mutation report: {error}")

else:
    st.info("No mutation report found. Run mutation testing first.")

st.divider()
st.caption("Intelligent Microservice Mutation Testing Framework")
