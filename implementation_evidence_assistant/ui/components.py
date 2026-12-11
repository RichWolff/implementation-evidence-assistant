"""Reusable Streamlit components for presenting chat messages.

Public objects:
    render_message: Display one user or assistant message with Markdown rendering.

Security behavior:
    Raw HTML is disabled when rendering message content.
"""

from collections.abc import Mapping

import streamlit as st


def render_message(message: Mapping[str, str]) -> None:
    """Render one user or assistant message with Markdown support.

    Args:
        message: Mapping with a supported ``role`` and Markdown ``content``.

    Returns:
        None. The message is written to the active Streamlit page.

    Raises:
        ValueError: If ``role`` is not ``user`` or ``assistant``.
    """
    role = message["role"]
    content = message["content"]

    if role not in {"user", "assistant"}:
        raise ValueError(f"Unsupported chat role: {role}")

    with st.chat_message(role, width="stretch"):
        st.markdown(content, unsafe_allow_html=False)
