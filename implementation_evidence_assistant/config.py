"""Load and validate application settings.

The module reads process environment variables and the project-root ``.env`` file. Existing
process environment values take precedence over values loaded from the file.

Public objects:
    Settings: Validated model, API, token-limit, and token-price configuration.
    load_settings: Load settings for the Streamlit application or another entry point.
    DEFAULT_MODEL: Model used when ``OPENAI_MODEL`` is not configured.
    DEFAULT_MAX_OUTPUT_TOKENS: Output limit used when none is configured.

Entry point:
    Call :func:`load_settings` during application startup.
"""

import os
from decimal import Decimal, InvalidOperation
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field

__all__ = ["DEFAULT_MAX_OUTPUT_TOKENS", "DEFAULT_MODEL", "Settings", "load_settings"]

DEFAULT_MODEL = "gpt-6-luna"
DEFAULT_MAX_OUTPUT_TOKENS = 10000
DEFAULT_ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


def _optional_price(env_name: str) -> Decimal | None:
    """Parse an optional nonnegative decimal price from an environment variable.

    Args:
        env_name: Environment variable containing the price in USD per million tokens.

    Returns:
        The parsed price, or ``None`` when the variable is unset or blank.

    Raises:
        ValueError: If the configured price is invalid, non-finite, or negative.
    """
    raw_price = os.getenv(env_name, "").strip()
    if not raw_price:
        return None

    try:
        price = Decimal(raw_price)
    except InvalidOperation as exc:
        raise ValueError(f"{env_name} must be a nonnegative number.") from exc

    if not price.is_finite() or price < 0:
        raise ValueError(f"{env_name} must be a nonnegative number.")
    return price


class Settings(BaseModel):
    """Validated runtime settings used by the application.

    Attributes:
        openai_api_key: Optional credential used to authenticate model requests.
        openai_model: Model identifier sent to the configured provider.
        openai_base_url: Optional base URL for an OpenAI-compatible API endpoint.
        openai_max_output_tokens: Positive maximum output-token limit for a request.
        openai_input_price_per_million_tokens: Optional uncached input rate in USD.
        openai_cached_input_price_per_million_tokens: Optional cached input rate in USD.
        openai_output_price_per_million_tokens: Optional output rate in USD.
    """

    openai_api_key: str | None = None
    openai_model: str = DEFAULT_MODEL
    openai_base_url: str | None = None
    openai_max_output_tokens: int = Field(default=DEFAULT_MAX_OUTPUT_TOKENS, gt=0)
    openai_input_price_per_million_tokens: Decimal | None = Field(
        default=None, ge=0, allow_inf_nan=False
    )
    openai_cached_input_price_per_million_tokens: Decimal | None = Field(
        default=None, ge=0, allow_inf_nan=False
    )
    openai_output_price_per_million_tokens: Decimal | None = Field(
        default=None, ge=0, allow_inf_nan=False
    )


def load_settings(env_file: Path = DEFAULT_ENV_FILE) -> Settings:
    """Load and validate application settings from a dotenv file and process environment.

    Existing process environment variables take precedence over values in the dotenv file.

    Args:
        env_file: Path to the dotenv file. Defaults to the project-root `.env` file.

    Returns:
        Parsed application settings.

    Raises:
        ValueError: If a token limit or token price is invalid.
    """
    load_dotenv(dotenv_path=env_file, override=False)

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if api_key == "your_openai_api_key_here":
        api_key = ""

    base_url = os.getenv("OPENAI_BASE_URL", "").strip() or None
    raw_max_output_tokens = os.getenv("OPENAI_MAX_OUTPUT_TOKENS", "").strip()
    max_output_tokens = (
        int(raw_max_output_tokens) if raw_max_output_tokens else DEFAULT_MAX_OUTPUT_TOKENS
    )
    input_price = _optional_price("OPENAI_INPUT_PRICE_PER_MILLION_TOKENS")
    cached_input_price = _optional_price("OPENAI_CACHED_INPUT_PRICE_PER_MILLION_TOKENS")
    output_price = _optional_price("OPENAI_OUTPUT_PRICE_PER_MILLION_TOKENS")

    return Settings(
        openai_api_key=api_key or None,
        openai_model=os.getenv("OPENAI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL,
        openai_base_url=base_url,
        openai_max_output_tokens=max_output_tokens,
        openai_input_price_per_million_tokens=input_price,
        openai_cached_input_price_per_million_tokens=cached_input_price,
        openai_output_price_per_million_tokens=output_price,
    )
