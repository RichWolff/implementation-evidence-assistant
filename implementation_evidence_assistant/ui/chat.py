"""Configure the chat page and coordinate user/model interactions.

This module owns Streamlit page setup, session-state initialization, settings loading, and
submission flow. Message presentation is delegated to ``ui.components``; model requests are
delegated to ``llm``.

Public objects:
    run_chat_app: Main UI entry point called by the root ``app.py`` script.

Private helpers:
    _submit_prompt: Append and render a user prompt, call the model, and render its reply.
"""

import streamlit as st

from implementation_evidence_assistant.config import Settings, load_settings
from implementation_evidence_assistant.llm import OpenAIChatError, create_reply
from implementation_evidence_assistant.ui.components import render_message


def _submit_prompt(prompt: str, settings: Settings) -> None:
    """Submit one prompt and update the rendered conversation.

    Args:
        prompt: Text submitted by the user.
        settings: Validated runtime settings for the model request.

    Returns:
        None. A model error is displayed in the page and leaves the user prompt in history.
    """
    messages = st.session_state.messages
    user_message = {"role": "user", "content": prompt}
    messages.append(user_message)
    render_message(user_message)

    with st.spinner("Thinking…"):
        try:
            reply = create_reply(messages, settings)
        except OpenAIChatError as exc:
            st.error(str(exc))
            return

    assistant_message = {"role": "assistant", "content": reply}
    messages.append(assistant_message)
    render_message(assistant_message)


def run_chat_app() -> None:
    """Configure and render the Streamlit chat application.

    Returns:
        None. Invalid configuration is displayed and stops the current Streamlit run.
    """
    st.set_page_config(
        page_title="Implementation Evidence Assistant",
        page_icon="🧾",
        layout="wide",
    )
    st.title("Implementation Evidence Assistant")
    st.caption("Ask questions about implementation work and the evidence behind it.")

    try:
        settings = load_settings()
    except ValueError as exc:
        st.error(f"Invalid app configuration: {exc}")
        st.stop()

    if settings.openai_api_key is None:
        st.info("Add your OpenAI API key to `.env` to enable chat.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        render_message(message)

    prompt = st.chat_input("What would you like to investigate?", width="stretch")
    if prompt:
        _submit_prompt(prompt, settings)
