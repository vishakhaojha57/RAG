"""Talks to the language model."""


def generate_reply(messages: list[dict], tools: list[dict] | None = None) -> str:
    """Return the assistant's reply to a conversation.

    Args:
        messages: The conversation so far, oldest first, for example
            [{"role": "user", "content": "Where is my order?"}].
        tools: Descriptions of the functions the model may ask to call.

    Returns:
        The assistant's final text.
    """
    # TODO: choose a provider, add its SDK to requirements.txt, read the key from settings.
    # TODO: write a system prompt (role, tone, "say so when you don't know").
    # TODO: send the messages and return the reply text.
    # TODO: when the model asks for a tool, run it, send back the result, and repeat.
    # TODO: handle timeouts, rate limits and API errors.
    raise NotImplementedError
