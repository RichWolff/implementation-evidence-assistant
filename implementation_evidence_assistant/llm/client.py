"""Send chat requests to the configured Responses API provider.

The client validates that credentials are configured, sends the conversation, records the
provider response with local cost metadata, and returns generated text.

Public objects:
    SYSTEM_INSTRUCTIONS: Behavioral instructions supplied with every model request.
    OpenAIChatError: Application-level error raised for request/configuration failures.
    create_reply: Main request entry point used by the Streamlit UI.

Private helpers:
    _cost_metadata: Calculate and describe a local estimate from response usage and configured
        rates.
"""

from collections.abc import Sequence
from decimal import Decimal

from openai import APIError, OpenAI
from openai.types.responses import ResponseInputItemParam

from implementation_evidence_assistant.config import Settings
from implementation_evidence_assistant.logging import append_response

SYSTEM_INSTRUCTIONS = (
    "You are an implementation evidence assistant. Help the user reason about implementation "
    "work and its evidence. Be clear about what is known, what is inferred, and what evidence "
    "is still missing. Do not claim to have inspected files, systems, or evidence that the user "
    "has not provided."
)


class OpenAIChatError(RuntimeError):
    """Represent a model configuration, request, or response-content failure.

    The UI catches this exception and displays its message to the user.
    """


def _cost_metadata(response: object, settings: Settings) -> dict[str, int | str | None]:
    """Build local cost metadata from response usage and configured token rates.

    Args:
        response: Provider response object, possibly containing token-usage details.
        settings: Runtime settings containing model identity and optional per-token rates.

    Returns:
        A JSON-compatible mapping of model, token counts, configured rates, and estimated cost.
        The estimate is ``None`` when required usage or price data is unavailable.
    """
    usage = getattr(response, "usage", None)
    input_tokens = getattr(usage, "input_tokens", None)
    output_tokens = getattr(usage, "output_tokens", None)
    input_details = getattr(usage, "input_tokens_details", None)
    cached_input_tokens = getattr(input_details, "cached_tokens", 0) or 0

    input_price = settings.openai_input_price_per_million_tokens
    cached_input_price = settings.openai_cached_input_price_per_million_tokens
    if cached_input_price is None:
        cached_input_price = input_price
    output_price = settings.openai_output_price_per_million_tokens
    estimated_cost: str | None = None

    if (
        input_tokens is not None
        and output_tokens is not None
        and input_price is not None
        and cached_input_price is not None
        and output_price is not None
    ):
        uncached_input_tokens = max(input_tokens - cached_input_tokens, 0)
        total = (
            Decimal(uncached_input_tokens) * input_price
            + Decimal(cached_input_tokens) * cached_input_price
            + Decimal(output_tokens) * output_price
        ) / Decimal(1_000_000)
        estimated_cost = str(total)

    return {
        "model": settings.openai_model,
        "currency": "USD",
        "input_tokens": input_tokens,
        "cached_input_tokens": cached_input_tokens if input_tokens is not None else None,
        "output_tokens": output_tokens,
        "input_price_per_million_tokens": str(input_price) if input_price is not None else None,
        "cached_input_price_per_million_tokens": (
            str(cached_input_price) if cached_input_price is not None else None
        ),
        "output_price_per_million_tokens": str(output_price) if output_price is not None else None,
        "estimated_cost_usd": estimated_cost,
    }


def create_reply(messages: Sequence[ResponseInputItemParam], settings: Settings) -> str:
    """Submit conversation messages and return the model's text reply.

    Args:
        messages: Conversation items to provide as input to the model.
        settings: Validated application settings for this request.

    Returns:
        The model's generated text response.

    Raises:
        OpenAIChatError: If credentials are missing, the request fails, or the response has no
            generated text.
    """
    if not settings.openai_api_key:
        raise OpenAIChatError("Set OPENAI_API_KEY in your .env file before sending a message.")

    client = OpenAI(
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url,
    )

    try:
        response = client.responses.create(
            model=settings.openai_model,
            instructions=SYSTEM_INSTRUCTIONS,
            input=list(messages),
            max_output_tokens=settings.openai_max_output_tokens,
        )
    except APIError as exc:
        raise OpenAIChatError(f"OpenAI request failed: {exc}") from exc

    logged_response = response.model_dump(mode="json")
    logged_response["local_cost_estimate"] = _cost_metadata(response, settings)
    append_response(logged_response)
    reply = response.output_text

    if not reply:
        raise OpenAIChatError("The model returned no text. Please try again.")

    return reply
