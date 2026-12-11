"""Append provider response records to daily JSON Lines logs.

Each call writes one JSON-compatible response record to the file for the machine's local
calendar date. Write failures are reported through the standard application logger so a logging
problem does not discard the model reply.

Public objects:
    append_response: Append one response record to the current day's log.

Private helpers:
    _responses_path: Resolve the log path for the current local date.

Entry point:
    The model client calls :func:`append_response` after a provider response is received.
"""

import json
import logging
from datetime import datetime
from pathlib import Path
from threading import Lock

_LOGS_DIR = Path(__file__).resolve().parents[2] / "logs"
_WRITE_LOCK = Lock()
_LOGGER = logging.getLogger(__name__)

__all__ = ["append_response"]


def _responses_path() -> Path:
    """Return the response log path for the current local calendar day.

    Returns:
        The root ``logs/responses-YYYY-MM-DD.jsonl`` path for today's local date.
    """
    date = datetime.now().astimezone().date().isoformat()
    return _LOGS_DIR / f"responses-{date}.jsonl"


def append_response(response: object) -> None:
    """Append one JSON-compatible provider response to the current day's log.

    Args:
        response: JSON-serializable provider response, including any local metadata.

    Returns:
        None. Serialization and filesystem failures are logged and suppressed.
    """
    path = _LOGS_DIR
    try:
        line = json.dumps(response, ensure_ascii=False, separators=(",", ":"))
        with _WRITE_LOCK:
            path = _responses_path()
            _LOGS_DIR.mkdir(exist_ok=True)
            with path.open("a", encoding="utf-8") as log_file:
                log_file.write(f"{line}\n")
    except OSError, TypeError, ValueError:
        _LOGGER.exception("Could not append the model response to %s", path)
