import streamlit as st
from auth.session_manager import SessionManager
from components.auth_pages import show_login_page
from components.sidebar import show_sidebar
from components.analysis_form import show_analysis_form
from components.footer import show_footer
from config.app_config import APP_NAME, APP_TAGLINE, APP_DESCRIPTION, APP_ICON
from services.ai_service import get_chat_response

# Must be the first Streamlit command
st.set_page_config(
    page_title="HIA - Health Insights Agent",
    page_icon="🩺",
    layout="wide"
)

# Initialize session
SessionManager.init_session()

# ---------------- FIX: Normalize current_session ----------------
# Ensure current_session is ALWAYS a dictionary
if "current_session" not in st.session_state:
    st.session_state.current_session = {
        "id": "demo-session",
        "title": "Demo Analysis Session"
    }
elif isinstance(st.session_state.current_session, str):
    st.session_state.current_session = {
        "id": st.session_state.current_session,
        "title": "Demo Analysis Session"
    }

# Hide Streamlit helper UI
st.markdown(
    """
    <style>
        div[data-testid="InputInstructions"] > span:nth-child(1) {
            visibility: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- UI FUNCTIONS ----------------

def show_welcome_screen():
    st.markdown(
        f"""
        <div style='text-align: center; padding: 50px;'>
            <h1>{APP_ICON} {APP_NAME}</h1>
            <h3>{APP_DESCRIPTION}</h3>
            <p style='font-size: 1.2em; color: #666;'>{APP_TAGLINE}</p>
            <p>Start by creating a new analysis session</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([2, 3, 2])
    with col2:
        if st.button("➕ Create New Analysis Session", use_container_width=True, type="primary"):
            st.session_state.current_session = {
                "id": "demo-session",
                "title": "Demo Analysis Session"
            }
            st.rerun()


def show_chat_history():
    # Demo mode: no stored chat history
    return []


def handle_chat_input(messages):
    if prompt := st.chat_input("Ask a follow-up question about the report..."):
        st.info(prompt)

        context_text = st.session_state.get("current_report_text", "")

        with st.spinner("Thinking..."):
            response = get_chat_response(prompt, context_text, messages)
            st.success(response)


def show_user_greeting():
    user = st.session_state.get("user")
    if user:
        display_name = user.get("name") or user.get("email", "Demo User")
        st.markdown(
            f"""
            <div style='text-align: right; padding: 1rem; color: #64B5F6; font-size: 1.1em;'>
                👋 Hi, {display_name}
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------------- MAIN APP ----------------

def main():
    SessionManager.init_session()

    # Demo mode → always authenticated
    if not SessionManager.is_authenticated():
        show_login_page()
        show_footer()
        return

    show_user_greeting()
    show_sidebar()

    session = st.session_state.get("current_session")

    if session and isinstance(session, dict):
        title = session.get("title", "Analysis Session")
        st.title(f"📊 {title}")

        messages = show_chat_history()

        if messages:
            with st.expander("New Analysis / Update Report", expanded=False):
                show_analysis_form()
            handle_chat_input(messages)
        else:
            show_analysis_form()
    else:
        show_welcome_screen()


if __name__ == "__main__":
    main()
