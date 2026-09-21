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

PROJECT_NAME = "LitAgentAI"
PROJECT_TAGLINE = "Multi-Agent Research Paper Intelligence"


# --------------------------------------------------------------------------
# THEME / STYLING
# --------------------------------------------------------------------------

def inject_theme():
    st.markdown(
        """
        <style>
        /* ---------- Base app background ---------- */
        .stApp {
            background-color: #0a0e17;
            color: #e5e9f0;
        }

        section[data-testid="stSidebar"] {
            background-color: #0d1220;
            border-right: 1px solid #1c2333;
        }

        section[data-testid="stSidebar"] > div {
            padding-top: 0.5rem;
        }

        /* ---------- Hide default chrome ---------- */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {
            background: transparent;
        }

        /* ---------- Tighten top spacing ---------- */
        .block-container {
            padding-top: 2.2rem !important;
            padding-bottom: 2rem !important;
        }

        /* ---------- Font ---------- */
        html, body, [class*="css"] {
            font-family: 'Inter', 'Segoe UI', sans-serif;
        }

        /* ---------- Custom hamburger for sidebar collapse ---------- */
        [data-testid="stSidebarCollapsedControl"],
        [data-testid="collapsedControl"] {
            background-color: #131a2c !important;
            border: 1px solid #232b40 !important;
            border-radius: 10px !important;
            top: 0.6rem !important;
            left: 0.6rem !important;
            box-shadow: 0 2px 8px rgba(0,0,0,0.4);
        }

        [data-testid="stSidebarCollapsedControl"] svg,
        [data-testid="collapsedControl"] svg {
            fill: #7fb3ff !important;
        }

        [data-testid="stSidebarNavCollapseButton"] {
            color: #7fb3ff !important;
        }

        /* ---------- Hero banner ---------- */
        .hero-banner {
            background: linear-gradient(135deg, #1c4f82 0%, #12345c 55%, #0c2440 100%);
            border-radius: 16px;
            padding: 28px 32px;
            margin-bottom: 22px;
            border: 1px solid #1f3a5c;
        }

        .hero-project {
            font-size: 30px;
            font-weight: 800;
            letter-spacing: 2px;
            text-transform: uppercase;
            color: #a9d2ff;
            margin: 0 0 10px 0;
        }

        .hero-title {
            font-size: 26px;
            font-weight: 700;
            color: #ffffff;
            margin: 0 0 4px 0;
        }

        .hero-subtitle {
            font-size: 14px;
            color: #b9c6dc;
            margin: 0;
        }

        /* ---------- Stats row (card under banner) ---------- */
        .stats-card {
            background-color: #0f1524;
            border: 1px solid #1c2333;
            border-radius: 14px;
            padding: 18px 10px;
            display: flex;
            justify-content: space-around;
            align-items: center;
            margin-bottom: 26px;
        }

        .stat-block {
            text-align: center;
            flex: 1;
        }

        .stat-number {
            font-size: 26px;
            font-weight: 700;
            color: #6fb0ff;
        }

        .stat-label {
            font-size: 12px;
            color: #8a93a6;
            margin-top: 2px;
        }

        .stat-divider {
            width: 1px;
            height: 34px;
            background-color: #232b40;
        }

        /* ---------- Section headers / cards ---------- */
        h1, h2, h3, h4, .stMarkdown h3 {
            color: #f1f4fa !important;
        }

        .section-card {
            background-color: #0f1524;
            border: 1px solid #1c2333;
            border-radius: 14px;
            padding: 20px 22px;
            margin-bottom: 16px;
        }

        .stats-card, .hero-banner {
            transition: box-shadow 0.2s ease, transform 0.2s ease;
        }

        .stats-card:hover, .hero-banner:hover {
            box-shadow: 0 6px 20px rgba(47, 111, 214, 0.18);
        }

        .stat-icon {
            font-size: 15px;
            margin-bottom: 2px;
            opacity: 0.85;
        }

        .info-box {
            background: linear-gradient(135deg, #163659, #0f2742);
            border: 1px solid #1f3a5c;
            border-radius: 10px;
            padding: 14px 16px;
            color: #d3e2f5;
            font-size: 14px;
        }

        /* ---------- Buttons ---------- */
        .stButton > button {
            background: linear-gradient(135deg, #2f6fd6, #1c4f9c);
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            padding: 0.55rem 1rem;
        }

        .stButton > button:hover {
            background: linear-gradient(135deg, #3a7fe8, #245bb0);
            color: white;
        }

        /* ---------- Inputs ---------- */
        .stTextInput > div > div > input,
        .stSelectbox > div > div {
            background-color: #131a2c !important;
            color: #e5e9f0 !important;
            border: 1px solid #232b40 !important;
            border-radius: 8px !important;
        }

        /* ---------- Tabs ---------- */
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
        }

        .stTabs [data-baseweb="tab"] {
            background-color: #0f1524;
            border: 1px solid #1c2333;
            border-radius: 8px 8px 0 0;
            color: #b9c6dc;
        }

        .stTabs [aria-selected="true"] {
            background-color: #1c4f82 !important;
            color: white !important;
        }

        /* ---------- Expander (past reports) ---------- */
        .streamlit-expanderHeader {
            background-color: #0f1524 !important;
            color: #e5e9f0 !important;
            border-radius: 8px !important;
            border: 1px solid #1c2333 !important;
        }

        hr, .stDivider {
            border-color: #1c2333 !important;
        }

        /* ======================================================
           SIDEBAR — brand card, avatar, nav, footer
           ====================================================== */

        /* ---------- Avatar image (rendered via st.image) ---------- */
        section[data-testid="stSidebar"] [data-testid="stImage"] {
            display: flex;
            justify-content: center;
            width: 100%;
        }

        section[data-testid="stSidebar"] [data-testid="stImage"] > div {
            display: flex;
            justify-content: center;
        }

        section[data-testid="stSidebar"] [data-testid="stImage"] img {
            border-radius: 50%;
            padding: 8px;
            background-color: #131a2c;
            border: 2px solid #2f6fd6;
            box-shadow: 0 0 0 4px rgba(47, 111, 214, 0.15),
                        0 4px 14px rgba(0, 0, 0, 0.35);
            transition: box-shadow 0.25s ease;
        }

        section[data-testid="stSidebar"] [data-testid="stImage"] img:hover {
            box-shadow: 0 0 0 5px rgba(47, 111, 214, 0.28),
                        0 4px 16px rgba(0, 0, 0, 0.4);
        }

        /* ---------- Brand block (name + tagline under avatar) ---------- */
        .sidebar-brand {
            text-align: center;
            margin: 10px 0 6px 0;
        }

        .sidebar-brand-name {
            font-size: 19px;
            font-weight: 800;
            letter-spacing: 0.4px;
            color: #ffffff;
            margin: 0;
        }

        .sidebar-brand-tag {
            font-size: 11px;
            color: #7a8399;
            text-transform: uppercase;
            letter-spacing: 1.1px;
            margin: 3px 0 0 0;
        }

        .sidebar-divider {
            height: 1px;
            background: linear-gradient(90deg, transparent, #232b40 50%, transparent);
            margin: 16px 0 14px 0;
            border: none;
        }

        /* ---------- Nav links (option_menu) ---------- */
        section[data-testid="stSidebar"] .nav-link {
            transition: background-color 0.18s ease, transform 0.18s ease !important;
        }

        section[data-testid="stSidebar"] .nav-link:hover {
            background-color: #131a2c !important;
            transform: translateX(2px);
        }

        section[data-testid="stSidebar"] .nav-link-selected {
            box-shadow: 0 4px 14px rgba(47, 111, 214, 0.35) !important;
        }

        /* ---------- Sidebar footer / status ---------- */
        .sidebar-footer {
            margin-top: 22px;
            padding-top: 14px;
            border-top: 1px solid #1c2333;
        }

        .sidebar-status {
            display: flex;
            align-items: center;
            gap: 8px;
            background-color: #0f1524;
            border: 1px solid #1c2333;
            border-radius: 10px;
            padding: 9px 12px;
            font-size: 12px;
            color: #8a93a6;
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background-color: #3fd07a;
            box-shadow: 0 0 6px #3fd07a;
            flex-shrink: 0;
        }

        .sidebar-version {
            text-align: center;
            font-size: 10.5px;
            color: #4a5266;
            margin-top: 10px;
            letter-spacing: 0.5px;
        }

        /* ======================================================
           PAGE HEADER (Search Papers, etc.)
           ====================================================== */

        .page-header {
            display: flex;
            align-items: center;
            gap: 16px;
            margin-bottom: 26px;
        }

        .page-header-icon {
            width: 54px;
            height: 54px;
            border-radius: 14px;
            background: linear-gradient(135deg, #2f6fd6, #1c4f9c);
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            box-shadow: 0 4px 16px rgba(47, 111, 214, 0.35);
        }

        .page-header-icon svg {
            width: 24px;
            height: 24px;
        }

        .page-header-text h1 {
            margin: 0;
            font-size: 27px;
            font-weight: 800;
            color: #ffffff !important;
            line-height: 1.15;
        }

        .page-header-text p {
            margin: 4px 0 0 0;
            font-size: 13.5px;
            color: #8a93a6;
        }

        /* ---------- Ranked paper result cards ---------- */
        .paper-card {
            background-color: #0f1524;
            border: 1px solid #1c2333;
            border-radius: 14px;
            padding: 15px 18px;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 14px;
            transition: border-color 0.2s ease, transform 0.2s ease;
        }

        .paper-card:hover {
            border-color: #2f6fd6;
            transform: translateY(-2px);
        }

        .paper-rank {
            width: 32px;
            height: 32px;
            border-radius: 9px;
            background: linear-gradient(135deg, #2f6fd6, #1c4f9c);
            color: white;
            font-weight: 700;
            font-size: 13px;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }

        .paper-info {
            flex: 1;
            min-width: 0;
        }

        .paper-name {
            color: #f1f4fa;
            font-size: 14.5px;
            font-weight: 600;
            margin: 0 0 8px 0;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .paper-score-row {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .paper-score-bar-bg {
            flex: 1;
            height: 6px;
            border-radius: 4px;
            background-color: #1c2333;
            overflow: hidden;
        }

        .paper-score-bar-fill {
            height: 100%;
            border-radius: 4px;
            background: linear-gradient(90deg, #2f6fd6, #7fb3ff);
        }

        .paper-score-text {
            font-size: 11.5px;
            color: #8a93a6;
            flex-shrink: 0;
            min-width: 42px;
            text-align: right;
            font-variant-numeric: tabular-nums;
        }

        /* ---------- Comparison section label ---------- */
        .comparison-heading {
            display: flex;
            align-items: center;
            gap: 8px;
            margin: 26px 0 10px 0;
        }

        .comparison-heading h3 {
            margin: 0 !important;
        }

        .comparison-badge {
            font-size: 11px;
            font-weight: 600;
            color: #a9d2ff;
            background: rgba(47, 111, 214, 0.15);
            border: 1px solid rgba(47, 111, 214, 0.35);
            border-radius: 20px;
            padding: 3px 10px;
        }

        /* ---------- Themed alert boxes (success / info / warning / error) ---------- */
        div[data-testid="stAlert"] {
            border-radius: 10px !important;
            border: 1px solid #1c2333 !important;
            background-color: #0f1524 !important;
        }

        /* ---------- Skeleton loading cards (search in flight) ---------- */
        @keyframes skeleton-pulse {
            0%   { opacity: 1; }
            50%  { opacity: 0.35; }
            100% { opacity: 1; }
        }

        .skeleton-card {
            background-color: #0f1524;
            border: 1px solid #1c2333;
            border-radius: 14px;
            padding: 15px 18px;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 14px;
        }

        .skeleton-rank {
            width: 32px;
            height: 32px;
            border-radius: 9px;
            background-color: #1c2333;
            flex-shrink: 0;
            animation: skeleton-pulse 1.3s ease-in-out infinite;
        }

        .skeleton-lines {
            flex: 1;
        }

        .skeleton-line {
            height: 10px;
            border-radius: 4px;
            background-color: #1c2333;
            animation: skeleton-pulse 1.3s ease-in-out infinite;
        }

        .skeleton-line.long {
            width: 70%;
            margin-bottom: 8px;
        }

        .skeleton-line.short {
            width: 35%;
        }

        /* ---------- Empty state (no search performed yet) ---------- */
        .empty-state {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 56px 20px 40px 20px;
        }

        .empty-state-icon {
            width: 60px;
            height: 60px;
            border-radius: 16px;
            background: rgba(47, 111, 214, 0.12);
            border: 1px solid #1f3a5c;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 16px;
        }

        .empty-state-icon svg {
            width: 26px;
            height: 26px;
        }

        .empty-state h4 {
            color: #c4cede !important;
            margin: 0 0 6px 0;
            font-size: 15px;
            font-weight: 600;
        }

        .empty-state p {
            margin: 0;
            font-size: 13px;
            color: #5a6478;
            max-width: 340px;
            line-height: 1.5;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero_banner(title: str, subtitle: str, searches: int, reports: int, papers: int):
    st.markdown(
        f"""
        <div class="hero-banner">
            <p class="hero-project">{PROJECT_NAME}</p>
            <p class="hero-title">{title}</p>
            <p class="hero-subtitle">{subtitle}</p>
        </div>

        <div class="stats-card">
            <div class="stat-block">
                <div class="stat-icon">🔎</div>
                <div class="stat-number">{searches}</div>
                <div class="stat-label">Searches</div>
            </div>
            <div class="stat-divider"></div>
            <div class="stat-block">
                <div class="stat-icon">📄</div>
                <div class="stat-number">{reports}</div>
                <div class="stat-label">Reports</div>
            </div>
            <div class="stat-divider"></div>
            <div class="stat-block">
                <div class="stat-icon">📚</div>
                <div class="stat-number">{papers}</div>
                <div class="stat-label">Papers</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def sidebar_brand():
    """Centered avatar + brand name/tagline block at the top of the sidebar."""

    st.image(
        "https://img.icons8.com/color/96/artificial-intelligence.png",
        width=64,
    )

    st.markdown(
        f"""
        <div class="sidebar-brand">
            <p class="sidebar-brand-name">{PROJECT_NAME}</p>
            <p class="sidebar-brand-tag">{PROJECT_TAGLINE}</p>
        </div>
        <hr class="sidebar-divider" />
        """,
        unsafe_allow_html=True,
    )


def sidebar_footer():
    """Small status card + version tag pinned under the nav menu."""

    st.markdown(
        """
        <div class="sidebar-footer">
            <div class="sidebar-status">
                <div class="status-dot"></div>
                <span>All systems operational</span>
            </div>
            <p class="sidebar-version">LitAgentAI &middot; v1.0</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _get_dashboard_counts():
    """Best-effort fetch of real counts; falls back to session/zero on failure."""
    searches = st.session_state.get("search_count", 0)

    reports_count = 0
    papers_count = 0

    try:
        reports = get(LIST_REPORTS_ENDPOINT)
        reports_count = len(reports) if reports else 0
    except Exception:
        reports_count = st.session_state.get("reports_count", 0)

    try:
        papers_result = get(LIST_PAPERS_ENDPOINT)
        papers_list = papers_result.get("papers", []) if papers_result else []
        papers_count = len(papers_list)
    except Exception:
        papers_count = st.session_state.get("papers_count", 0)

    return searches, reports_count, papers_count


# --------------------------------------------------------------------------
# MAIN ENTRY
# --------------------------------------------------------------------------

def show_dashboard():

    inject_theme()

    if "search_count" not in st.session_state:
        st.session_state.search_count = 0

    with st.sidebar:

        sidebar_brand()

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
            styles={
                "container": {
                    "padding": "0",
                    "background-color": "#0d1220",
                },
                "icon": {
                    "color": "#7fb3ff",
                    "font-size": "16px",
                },
                "nav-link": {
                    "font-size": "14px",
                    "font-weight": "500",
                    "text-align": "left",
                    "margin": "4px 0",
                    "padding": "10px 14px",
                    "color": "#c4cede",
                    "border-radius": "10px",
                },
                "nav-link-selected": {
                    "background": "linear-gradient(135deg, #2f6fd6, #1c4f9c)",
                    "color": "white",
                    "font-weight": "600",
                },
            },
        )

        sidebar_footer()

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

    searches, reports_count, papers_count = _get_dashboard_counts()

    hero_banner(
        title="Welcome back, researcher",
        subtitle=f"{PROJECT_TAGLINE} — search, summarize and compare papers with your AI agents.",
        searches=searches,
        reports=reports_count,
        papers=papers_count,
    )

    st.markdown("### Recent Activity")
    st.markdown(
        '<div class="info-box">No recent activity yet — run a search or '
        'generate a report to see it show up here.</div>',
        unsafe_allow_html=True,
    )


def _skeleton_paper_cards(n: int = 3) -> str:
    """HTML for n pulsing skeleton cards, shown while a search request is in flight."""

    card = """
        <div class="skeleton-card">
            <div class="skeleton-rank"></div>
            <div class="skeleton-lines">
                <div class="skeleton-line long"></div>
                <div class="skeleton-line short"></div>
            </div>
        </div>
    """
    return card * n


def search_page():

    st.markdown(
        """
        <div class="page-header">
            <div class="page-header-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <circle cx="11" cy="11" r="6" stroke="white" stroke-width="2"/>
                    <line x1="20" y1="20" x2="15.65" y2="15.65" stroke="white" stroke-width="2" stroke-linecap="round"/>
                </svg>
            </div>
            <div class="page-header-text">
                <h1>Search Papers</h1>
                <p>Enter a topic and your AI agents will retrieve, rank, and compare the most relevant research papers.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    topic = st.text_input(
        "Research Topic",
        placeholder="Transformer Models",
    )

    clicked = st.button(
        "Search Papers",
        use_container_width=True,
    )

    if not clicked:
        # Empty state: only shown before the user has ever run a successful search.
        if st.session_state.get("search_count", 0) == 0:
            st.markdown(
                """
                <div class="empty-state">
                    <div class="empty-state-icon">
                        <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                            <circle cx="11" cy="11" r="6" stroke="#7fb3ff" stroke-width="2"/>
                            <line x1="20" y1="20" x2="15.65" y2="15.65" stroke="#7fb3ff" stroke-width="2" stroke-linecap="round"/>
                        </svg>
                    </div>
                    <h4>Nothing searched yet</h4>
                    <p>Try a topic like "Transformer Models" or "Reinforcement Learning" and hit
                    Search Papers to see ranked, AI-compared results here.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        return

    if not topic.strip():
        st.warning("Enter a topic.")
        return

    results_placeholder = st.empty()
    results_placeholder.markdown(
        _skeleton_paper_cards(3),
        unsafe_allow_html=True,
    )

    try:

        response = search_papers(
            query=topic,
            top_k=5
        )

        results_placeholder.empty()

        st.session_state.search_count = st.session_state.get("search_count", 0) + 1

        results = response.get("results", [])
        comparison = response.get("comparison", {})

        if not results:
            st.info("No relevant papers found.")
            return

        st.success(f"Found {len(results)} relevant paper(s).")

        st.markdown("#### Ranked Results")

        for paper in results:
            score = paper["relevance_score"]
            score_pct = max(0, min(100, round(score * 100, 1)))

            st.markdown(
                f"""
                <div class="paper-card">
                    <div class="paper-rank">{paper['rank']}</div>
                    <div class="paper-info">
                        <p class="paper-name">{paper['file_name']}</p>
                        <div class="paper-score-row">
                            <div class="paper-score-bar-bg">
                                <div class="paper-score-bar-fill" style="width:{score_pct}%;"></div>
                            </div>
                            <span class="paper-score-text">{score:.3f}</span>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        if comparison:

            comparison_text = comparison.get("comparison", "")

            st.markdown(
                """
                <div class="comparison-heading">
                    <h3>Paper Comparison</h3>
                    <span class="comparison-badge">AI-generated</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if comparison_text:
                st.markdown(comparison_text)
            else:
                st.info("Comparison could not be generated.")

    except ApiError as e:
        results_placeholder.empty()
        st.error(e.message)

    except Exception as e:
        results_placeholder.empty()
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

            st.session_state.search_count = st.session_state.get("search_count", 0) + 1
            st.session_state.reports_count = st.session_state.get("reports_count", 0) + 1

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