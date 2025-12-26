import streamlit as st
from datetime import datetime, timedelta
from config.app_config import SESSION_TIMEOUT_MINUTES

class SessionManager:
    @staticmethod
    def init_session():
        """
        Initialize session without authentication (local/demo mode).
        """
        # Initialize session only once
        if 'session_initialized' not in st.session_state:
            st.session_state.session_initialized = True

        # --- BYPASS AUTH SERVICE ---
        # Create a dummy user if not exists
        if 'user' not in st.session_state:
            st.session_state.user = {
                "id": "local-user",
                "email": "demo@local",
                "name": "Demo User"
            }

        # Track last activity
        if 'last_activity' in st.session_state:
            idle_time = datetime.now() - st.session_state.last_activity
            if idle_time > timedelta(minutes=SESSION_TIMEOUT_MINUTES):
                SessionManager.clear_session_state()
                st.warning("Session expired. Restarting demo session.")
                st.rerun()

        st.session_state.last_activity = datetime.now()

    @staticmethod
    def clear_session_state():
        """Clear session state (demo-safe)."""
        keys_to_keep = ['session_initialized']
        for key in list(st.session_state.keys()):
            if key not in keys_to_keep:
                del st.session_state[key]

    @staticmethod
    def is_authenticated():
        """Always authenticated in demo mode."""
        return True

    @staticmethod
    def create_chat_session():
        """Mock chat session creation."""
        return True, "demo-session-id"

    @staticmethod
    def get_user_sessions():
        """Return empty demo sessions list."""
        return True, []

    @staticmethod
    def delete_session(session_id):
        """Mock delete session."""
        return True, "Session deleted (demo)"

    @staticmethod
    def logout():
        """Clear session and restart demo user."""
        SessionManager.clear_session_state()
        st.rerun()

    @staticmethod
    def login(email=None, password=None):
        """Mock login (always succeeds)."""
        st.session_state.user = {
            "id": "local-user",
            "email": email or "demo@local",
            "name": "Demo User"
        }
        return True, st.session_state.user
