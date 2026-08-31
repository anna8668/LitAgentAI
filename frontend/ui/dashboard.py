import streamlit as st
from streamlit_option_menu import option_menu

from ui.components import header
from services.search_service import search_papers
from utils.api import post_query, get, ApiError
from utils.constants import (
    LIST_PAPERS_ENDPOINT,
    SUMMARIZE_EXISTING_ENDPOINT,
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

            # Get ranked papers
            results = response.get(
                "results",
                []
            )

            # Get comparison result
            comparison = response.get(
                "comparison",
                {}
            )

            if not results:
                st.info(
                    "No relevant papers found."
                )
                return

            st.success(
                f"Found {len(results)} relevant paper(s)."
            )

            # --------------------------------
            # DISPLAY RANKED PAPERS
            # --------------------------------

            for paper in results:

                st.divider()

                st.subheader(
                    f"{paper['rank']}. {paper['file_name']}"
                )

                st.write(
                    f"Relevance Score: "
                    f"{paper['relevance_score']:.3f}"
                )

                chunks = paper.get(
                    "chunks",
                    []
                )

                for chunk in chunks:

                    st.caption(
                        f"Page {chunk.get('page', 'N/A')}"
                    )

                    st.write(
                        chunk.get(
                            "text",
                            ""
                        )
                    )

            # --------------------------------
            # DISPLAY COMPARISON
            # --------------------------------

            if comparison:

                st.divider()

                st.title(
                    "Paper Comparison"
                )

                comparison_text = comparison.get(
                    "comparison",
                    ""
                )

                if comparison_text:

                    st.markdown(
                        comparison_text
                    )

                else:

                    st.info(
                        "Comparison could not be generated."
                    )

        except ApiError as e:

            st.error(
                e.message
            )

        except Exception as e:

            st.error(
                f"Search failed: {str(e)}"
            )


def reports_page():

    st.title("Reports")

    st.write(
        "Select a research paper to generate a one-page AI summary."
    )

    try:

        result = get(
            LIST_PAPERS_ENDPOINT
        )

        papers = result.get(
            "papers",
            []
        )

    except ApiError as e:

        st.error(
            e.message
        )

        papers = []

    if not papers:

        st.info(
            "No papers found in the data folder."
        )

        return

    selected_paper = st.selectbox(
        "Choose a research paper",
        options=papers,
    )

    if st.button(
        "Summarize Report",
        use_container_width=True
    ):

        with st.spinner(
            "Summarizing... this may take a moment."
        ):

            try:

                result = post_query(
                    SUMMARIZE_EXISTING_ENDPOINT,
                    params={
                        "filename": selected_paper
                    },
                )

                st.success(
                    "Summary generated."
                )

                st.subheader(
                    f"Summary: {result['filename']}"
                )

                st.write(
                    result["summary"]
                )

            except ApiError as e:

                st.error(
                    e.message
                )