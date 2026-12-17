
import streamlit as st
import requests
from paper_library import load_papers, save_paper

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Research Intelligence Agent",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Research Intelligence Agent")
st.caption("An intelligent multi-agent system for research paper analysis")

# ---------------- SIDEBAR NAVIGATION ----------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard",
        "Paper Library",
        "Upload Research Paper",
        "Ask Questions",
        "Compare Papers",
        "Research Gap Detection"
    ]
)

papers = load_papers()


def get_paper_options():
    return {
        paper["filename"]: paper["paper_id"]
        for paper in papers
    }


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.header("Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Research Papers", len(papers))

    with col2:
        st.metric("Available Features", 6)

    st.subheader("Project Features")

    st.markdown("""
    - 📄 Upload and process research papers
    - 📚 Manage research paper library
    - 💬 Ask questions about individual papers
    - 🔍 Compare two research papers
    - 🧠 Identify research gaps
    - 📊 Evaluate answer quality
    """)


# ---------------- PAPER LIBRARY ----------------

elif page == "Paper Library":

    st.header("📚 Research Paper Library")

    if papers:

        st.write(f"Total papers uploaded: **{len(papers)}**")

        for paper in papers:

            with st.expander(paper["filename"]):

                st.write("Paper ID:", paper["paper_id"])
                st.write("Total Pages:", paper["pages"])
                st.write("Total Chunks:", paper["chunks"])

    else:
        st.info("No research papers uploaded yet.")


# ---------------- UPLOAD RESEARCH PAPER ----------------

elif page == "Upload Research Paper":

    st.header("📄 Upload Research Paper")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.write("Selected file:", uploaded_file.name)

        if st.button("Upload and Process PDF"):

            with st.spinner("Processing your research paper..."):

                try:

                    response = requests.post(
                        f"{API_URL}/upload-pdf",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                "application/pdf"
                            )
                        },
                        timeout=600
                    )

                    if response.status_code == 200:

                        result = response.json()

                        save_paper(
                            result["paper_id"],
                            uploaded_file.name,
                            result["total_pages"],
                            result["total_chunks"]
                        )

                        st.success(
                            "Research paper uploaded successfully!"
                        )

                        st.write("Paper ID:", result["paper_id"])
                        st.write("Total Pages:", result["total_pages"])
                        st.write("Total Chunks:", result["total_chunks"])

                        st.rerun()

                    else:
                        st.error(response.text)

                except requests.exceptions.RequestException as e:
                    st.error(f"Connection error: {e}")


# ---------------- ASK QUESTIONS ----------------

elif page == "Ask Questions":

    st.header("💬 Ask Questions About a Research Paper")

    if papers:

        paper_options = get_paper_options()

        selected_paper = st.selectbox(
            "Select a research paper",
            list(paper_options.keys())
        )

        question = st.text_area(
            "Enter your question"
        )

        if st.button("Get Answer"):

            if question.strip():

                paper_id = paper_options[selected_paper]

                with st.spinner("Analyzing the research paper..."):

                    try:

                        response = requests.post(
                            f"{API_URL}/ask",
                            json={
                                "question": question,
                                "paper_id": paper_id
                            },
                            timeout=600
                        )

                        if response.status_code == 200:

                            result = response.json()

                            # Answer
                            st.subheader("Answer")
                            st.markdown(result["answer"])

                            # Evaluation
                            st.divider()
                            st.subheader("📊 Answer Quality Evaluation")

                            evaluation = result.get("evaluation", {})

                            col1, col2 = st.columns(2)

                            with col1:
                                st.metric(
                                    "Evaluation Score",
                                    evaluation.get("score", "N/A")
                                )

                            with col2:
                                st.metric(
                                    "Evaluation Status",
                                    evaluation.get("status", "Not available")
                                )

                            checks = evaluation.get("checks", {})

                            for check, passed in checks.items():

                                st.write(
                                    f"{'✅' if passed else '❌'} "
                                    f"{check.replace('_', ' ').title()}"
                                )

                            st.caption(
                                "These are structural checks, not a measure "
                                "of factual accuracy."
                            )

                            # Sources
                            st.divider()
                            st.subheader("📚 Retrieved Sources")

                            st.write(
                                "Retrieved chunks:",
                                result.get("retrieved_chunks", 0)
                            )

                            for source in result.get("sources", []):

                                with st.expander(
                                    f"Chunk {source['chunk']} - "
                                    f"Page {source['page_number']}"
                                ):
                                    st.write(source["content"])

                            # Agent analysis
                            if result.get("agent_analysis"):

                                st.divider()
                                st.subheader("🤖 Agent Analysis")

                                st.markdown(
                                    result["agent_analysis"]
                                )

                        else:
                            st.error(response.text)

                    except requests.exceptions.RequestException as e:
                        st.error(f"Connection error: {e}")

            else:
                st.warning("Please enter a question.")

    else:
        st.info("Upload research papers first.")


# ---------------- COMPARE PAPERS ----------------

elif page == "Compare Papers":

    st.header("🔍 Compare Two Research Papers")

    if len(papers) >= 2:

        paper_options = get_paper_options()

        col1, col2 = st.columns(2)

        with col1:

            paper1_name = st.selectbox(
                "Select First Paper",
                list(paper_options.keys()),
                key="compare_paper1"
            )

        with col2:

            paper2_name = st.selectbox(
                "Select Second Paper",
                list(paper_options.keys()),
                index=1,
                key="compare_paper2"
            )

        if st.button("Compare Papers"):

            paper_id_1 = paper_options[paper1_name]
            paper_id_2 = paper_options[paper2_name]

            if paper_id_1 == paper_id_2:

                st.warning("Please select two different papers.")

            else:

                with st.spinner("Comparing research papers..."):

                    try:

                        response = requests.post(
                            f"{API_URL}/compare-papers",
                            json={
                                "paper_id_1": paper_id_1,
                                "paper_id_2": paper_id_2
                            },
                            timeout=600
                        )

                        if response.status_code == 200:

                            result = response.json()

                            if "error" in result:
                                st.error(result["error"])

                            else:

                                report = result["comparison_report"]

                                st.success("Comparison completed!")

                                st.subheader(
                                    "Research Paper Comparison Report"
                                )

                                st.markdown(report)

                                st.download_button(
                                    label="📥 Download Comparison Report",
                                    data=report,
                                    file_name="research_paper_comparison.txt",
                                    mime="text/plain"
                                )

                        else:
                            st.error(response.text)

                    except requests.exceptions.RequestException as e:
                        st.error(f"Connection error: {e}")

    else:
        st.warning(
            "Upload at least two research papers to compare."
        )


# ---------------- RESEARCH GAP DETECTION ----------------

elif page == "Research Gap Detection":

    st.header("🧠 Research Gap Detection")

    if len(papers) >= 2:

        paper_options = get_paper_options()

        col1, col2 = st.columns(2)

        with col1:

            paper1_name = st.selectbox(
                "Select First Research Paper",
                list(paper_options.keys()),
                key="gap_paper1"
            )

        with col2:

            paper2_name = st.selectbox(
                "Select Second Research Paper",
                list(paper_options.keys()),
                index=1,
                key="gap_paper2"
            )

        if st.button("Detect Research Gaps"):

            paper_id_1 = paper_options[paper1_name]
            paper_id_2 = paper_options[paper2_name]

            if paper_id_1 == paper_id_2:

                st.warning("Please select two different papers.")

            else:

                with st.spinner("Identifying research gaps..."):

                    try:

                        response = requests.post(
                            f"{API_URL}/research-gaps",
                            json={
                                "paper_id_1": paper_id_1,
                                "paper_id_2": paper_id_2
                            },
                            timeout=600
                        )

                        if response.status_code == 200:

                            result = response.json()

                            if "error" in result:
                                st.error(result["error"])

                            else:

                                report = result["research_gaps"]

                                st.success(
                                    "Research gap analysis completed!"
                                )

                                st.subheader(
                                    "Research Gap Analysis Report"
                                )

                                st.markdown(report)

                                st.download_button(
                                    label="📥 Download Research Gap Report",
                                    data=report,
                                    file_name="research_gap_analysis.txt",
                                    mime="text/plain"
                                )

                        else:
                            st.error(response.text)

                    except requests.exceptions.RequestException as e:
                        st.error(f"Connection error: {e}")

    else:
        st.warning(
            "Upload at least two research papers "
            "to detect research gaps."
        )
