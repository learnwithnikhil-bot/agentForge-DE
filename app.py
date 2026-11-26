import streamlit as st
import sys
import platform

# Application configuration
st.set_page_config(
    page_title="AgentForge DE",
    page_icon="⚡",
    layout="wide"
)

# Sidebar
st.sidebar.title("⚡ AgentForge DE")
st.sidebar.caption("Version 0.0.1")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Data Pipelines",
        "Data Quality",
        "Failure Laboratory",
        "Agent Skill Registry",
        "Evaluation Laboratory",
        "Observability"
    ]
)

# Overview page
if page == "Overview":

    st.title("⚡ AgentForge DE")

    st.subheader(
        "Data Engineering Intelligence Platform"
    )

    st.caption(
        "Build • Monitor • Investigate • Evaluate • Improve"
    )

    st.divider()

    st.header("Platform Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Data Pipelines", "0")
    col2.metric("Registered Skills", "0")
    col3.metric("Evaluations", "0")
    col4.metric("Incidents", "0")

    st.divider()

    st.header("System Environment")

    col1, col2, col3 = st.columns(3)

    col1.metric("Python", platform.python_version())
    col2.metric("Streamlit", st.__version__)
    col3.metric("Operating System", platform.system())

    st.code(sys.executable)

    st.divider()

    st.header("Development Milestone")

    st.success("Day 1: Application shell is running")

    st.info(
        "Next milestone: Synthetic data generation"
    )

# Other modules
else:

    st.title(page)

    st.warning("Module not initialized")

    st.info(
        "This module will be implemented "
        "in an upcoming development milestone."
    )

# Footer
st.sidebar.divider()
st.sidebar.caption("AgentForge DE | Development Build")