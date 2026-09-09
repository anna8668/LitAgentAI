import streamlit as st
from streamlit_option_menu import option_menu

from ui.components import header
from services.search_service import search_papers
from utils.api import post, post_query, get, ApiError
from utils.constants import (
    LIST_PAPERS_ENDPOINT,
    SUMMARIZE_EXISTING_ENDPOINT,
    GENERATE_REPORT_ENDPOINT,
    LIST_REPORTS_ENDPOINT,
)


def show_dashboard():

    with st.sidebar:

        st.image(
            "https://img.icons8.com/color/96/artificial-intelligence.png",
            width=80
        )

        st.caption("Research Assistant")

        st.markdown(
            """
            <h2 style="text-align:center; margin-bottom:0;">
                LitAgentAI
            </h2>

            <p style="
                text-align:center;
                color:gray;
                margin-top:0;
                margin-bottom:25px;
            ">
                AI Research Platform
            </p>
            """,
            unsafe_allow_html=True,
        )

        selected = option_menu(
            menu_title=None,
            options=[
                "Dashboard",
                "Search Papers",
                "Reports",
                "Logout",
            ],
            icons=[
                "house",
                "search",
                "file-earmark-text",
                "box-arrow-right",
            ],
            default_index=0,
        )

    if selected == "Dashboard":
        dashboard_home()

    elif selected == "Search Papers":
        search_page()

    elif selected == "Reports":
        reports_page()

    elif selected == "Logout":
        st.session_state.logged_in = False
        st.session_state.auth_token = None
        st.rerun()


def dashboard_home():

    header(
        "LitAgentAI",
        "AI-Powered Research Paper Discovery & Report Generation",
    )

    st.write(
        "Search research papers, generate AI-powered summaries, "
        "and manage your reports from one place."
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Total Searches", "0")

    with c2:
        st.metric("Reports", "0")

    with c3:
        st.metric("Papers", "0")

    st.divider()

    st.subheader("Recent Activity")

    st.info("No recent activity.")


def search_page():

    st.title("Search Papers")

    topic = st.text_input(
        "Research Topic",
        placeholder="Transformer Models",
    )

    if st.button(
        "Search Papers",
        use_container_width=True,
    ):

        if not topic.strip():
            st.warning("Enter a topic.")
            return

        try:

            with st.spinner(
                "Searching research papers..."
            ):

                response = search_papers(
                    query=topic,
                    top_k=5
                )

            results = response.get("results", [])
            comparison = response.get("comparison", {})

            if not results:
                st.info("No relevant papers found.")
                return

            st.success(f"Found {len(results)} relevant paper(s).")

            for paper in results:
                st.divider()
                st.subheader(f"{paper['rank']}. {paper['file_name']}")
                st.write(f"Relevance Score: {paper['relevance_score']:.3f}")

            if comparison:
                st.divider()
                st.title("Paper Comparison")

                comparison_text = comparison.get("comparison", "")

                if comparison_text:
                    st.markdown(comparison_text)
                else:
                    st.info("Comparison could not be generated.")

        except ApiError as e:
            st.error(e.message)

        except Exception as e:
            st.error(f"Search failed: {str(e)}")


def reports_page():

    st.title("Reports")

    tab_generate, tab_summarize, tab_history = st.tabs(
        ["Generate Report", "Summarize a Paper", "Past Reports"]
    )

    with tab_generate:
        generate_report_tab()

    with tab_summarize:
        summarize_paper_tab()

    with tab_history:
        past_reports_tab()


def generate_report_tab():

    st.subheader("Generate a Combined Research Report")

    st.write(
        "Enter a topic to retrieve relevant papers and generate "
        "a combined comparison and conflict report."
    )

    topic = st.text_input(
        "Research Topic",
        placeholder="Artificial Intelligence and Machine Learning",
        key="report_topic_input",
    )

    top_k = st.slider(
        "Number of papers to include",
        min_value=2,
        max_value=10,
        value=5,
        key="report_top_k_slider",
    )

    if st.button(
        "Generate Report",
        use_container_width=True,
        key="generate_report_button",
    ):

        if not topic.strip():
            st.warning("Enter a topic.")
            return

        try:

            with st.spinner(
                "Retrieving papers and generating report... "
                "this may take a moment."
            ):

                result = post(
                    GENERATE_REPORT_ENDPOINT,
                    payload={
                        "query": topic,
                        "top_k": top_k,
                    },
                    timeout=60,
                )

            st.success("Report generated and saved.")

            st.divider()

            st.subheader(f"Report: {result['query']}")

            st.caption(f"Generated at: {result['created_at']}")

            st.markdown("#### Ranked Papers")

            for paper in result.get("papers", []):
                st.write(
                    f"{paper['rank']}. {paper['file_name']} "
                    f"(relevance: {paper['relevance_score']:.3f})"
                )

            st.markdown("#### Comparison & Analysis")

            comparison_text = result.get("comparison", "")

            if comparison_text:
                st.markdown(comparison_text)
            else:
                st.info("No comparison text was generated.")

        except ApiError as e:
            st.error(e.message)

        except Exception as e:
            st.error(f"Report generation failed: {str(e)}")


def summarize_paper_tab():

    st.subheader("Summarize a Single Paper")

    st.write(
        "Select a research paper to generate a one-page AI summary."
    )

    try:

        result = get(LIST_PAPERS_ENDPOINT)
        papers = result.get("papers", [])

    except ApiError as e:
        st.error(e.message)
        papers = []

    if not papers:
        st.info("No papers found in the data folder.")
        return

    selected_paper = st.selectbox(
        "Choose a research paper",
        options=papers,
        key="summarize_paper_select",
    )

    if st.button(
        "Summarize Report",
        use_container_width=True,
        key="summarize_report_button",
    ):

        with st.spinner("Summarizing... this may take a moment."):

            try:

                result = post_query(
                    SUMMARIZE_EXISTING_ENDPOINT,
                    params={"filename": selected_paper},
                )

                st.success("Summary generated.")

                st.subheader(f"Summary: {result['filename']}")

                st.write(result["summary"])

            except ApiError as e:
                st.error(e.message)


def past_reports_tab():

    st.subheader("Past Generated Reports")

    try:

        reports = get(LIST_REPORTS_ENDPOINT)

    except ApiError as e:
        st.error(e.message)
        reports = []

    if not reports:
        st.info("No reports generated yet.")
        return

    for report in reports:

        with st.expander(
            f"{report['query']}  —  {report['created_at']}"
        ):

            st.markdown("**Ranked Papers**")

            for paper in report.get("papers", []):
                st.write(
                    f"{paper['rank']}. {paper['file_name']} "
                    f"(relevance: {paper['relevance_score']:.3f})"
                )

            st.markdown("**Comparison & Analysis**")

            comparison_text = report.get("comparison", "")

            if comparison_text:
                st.markdown(comparison_text)
