"""Public entry point for the Streamlit user interface.

The package re-exports the chat page runner; page orchestration and presentation components live
in separate modules.

Public objects:
    run_chat_app: Configure and render the Streamlit chat application.

Entry point:
    The repository-root ``app.py`` invokes :func:`run_chat_app`.
"""

from implementation_evidence_assistant.ui.chat import run_chat_app

__all__ = ["run_chat_app"]
