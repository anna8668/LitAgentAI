import streamlit as st
from streamlit_option_menu import option_menu
from ui.components import header


def show_dashboard():

    with st.sidebar:

        st.image(
            "https://img.icons8.com/color/96/artificial-intelligence.png",
            width=80
        )

        st.markdown("## LitAgentAI")
        st.caption("Research Assistant")

        selected = option_menu(
            menu_title=None,
            options=[
                "Dashboard",
                "Search Papers",
                "Reports",
                "Logout"
            ],
            icons=[
                "house",
                "search",
                "file-earmark-text",
                "box-arrow-right"
            ],
            default_index=0
        )

    if selected == "Dashboard":
        dashboard_home()

    elif selected == "Search Papers":
        search_page()

    elif selected == "Reports":
        reports_page()

    elif selected == "Logout":
        st.warning("Authentication will be added in Phase 3.")


def dashboard_home():

    header(
        "📚 LitAgentAI",
        "AI-powered Research Paper Discovery & Report Generation"
    )

    st.markdown("## Welcome Back 👋")

    st.caption(
        "Discover, summarize and generate AI-powered research reports."
    )

    st.divider()

    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Multi-Agent RAG Systems"
    )

    if st.button("🔍 Search", use_container_width=True):

        if topic.strip() == "":
            st.warning("Please enter a research topic.")
        else:
            st.success(f'Searching for "{topic}"...')

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="🔍 Total Searches",
            value="0"
        )

    with col2:
        st.metric(
            label="📄 Reports Generated",
            value="0"
        )

    with col3:
        st.metric(
            label="📚 Papers Retrieved",
            value="0"
        )

    st.divider()

    st.subheader("📜 Recent Activity")

    st.info("No recent searches yet.")

    st.divider()

    st.subheader("⚡ Quick Actions")

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🔍 Start New Search",
            use_container_width=True
        ):
            st.info("Search feature coming soon.")

    with col2:
        if st.button(
            "📄 View Reports",
            use_container_width=True
        ):
            st.info("Reports page coming soon.")


def search_page():

    header(
        "🔍 Search Papers",
        "Find relevant research papers using AI."
    )

    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Multi-Agent RAG Systems"
    )

    if st.button("Search Papers", use_container_width=True):

        if topic.strip() == "":
            st.warning("Please enter a research topic.")
            return

        st.success(f"Showing search results for: {topic}")

        st.divider()

        papers = [

            {
                "title": "Multi-Agent RAG Systems",
                "authors": "John Smith, Alice Brown",
                "year": "2025",
                "abstract": "This paper explores Retrieval-Augmented Generation using multiple AI agents working collaboratively."
            },

            {
                "title": "LLM Based Research Assistants",
                "authors": "David Lee",
                "year": "2024",
                "abstract": "A survey of AI-powered research assistants capable of retrieving, summarizing and generating reports."
            }

        ]

        for i, paper in enumerate(papers):

            with st.container(border=True):

                st.subheader(paper["title"])

                st.caption(
                    f'👤 {paper["authors"]} | 📅 {paper["year"]}'
                )

                st.write(paper["abstract"])

                col1, col2 = st.columns(2)

                with col1:

                    st.button(
                        "📄 View Details",
                        key=f"view_{i}",
                        use_container_width=True
                    )

                with col2:

                    st.button(
                        "🤖 Generate Report",
                        key=f"generate_{i}",
                        use_container_width=True
                    )

def reports_page():

    header(
        "📄 Reports",
        "View all your generated research reports."
    )

    st.info("No reports generated yet.")

    st.button(
        "🔍 Generate Your First Report",
        use_container_width=True
    )

    