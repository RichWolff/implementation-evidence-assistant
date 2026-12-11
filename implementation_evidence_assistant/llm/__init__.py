"""Public interface for model requests.

This package re-exports the chat request function and its application-level error type from
``client``.

Public objects:
    create_reply: Submit conversation messages and return the generated text.
    OpenAIChatError: Report missing model configuration, request failures, or empty replies.

Entry point:
    Call :func:`create_reply` from the application service or UI.
"""

from implementation_evidence_assistant.llm.client import OpenAIChatError, create_reply

__all__ = ["OpenAIChatError", "create_reply"]
