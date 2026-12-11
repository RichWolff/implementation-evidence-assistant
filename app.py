"""Launch the Streamlit application.

This root script keeps Streamlit's command-line entry point small and delegates page setup and
interaction handling to :func:`implementation_evidence_assistant.ui.run_chat_app`.

Entry point:
    Run with ``streamlit run app.py`` to launch the chat UI.
"""

from implementation_evidence_assistant.ui import run_chat_app

run_chat_app()
