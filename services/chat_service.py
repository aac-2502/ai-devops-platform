from api.llm_gateway import infer


def _extract_text_from_llm_response(response) -> str:
    if isinstance(response, str):
        return response

    if isinstance(response, dict):
        choices = response.get("choices")
        if isinstance(choices, list) and choices:
            first = choices[0]
            if isinstance(first, dict):
                text = first.get("text")
                if isinstance(text, str) and text.strip():
                    return text.strip()

                message = first.get("message")
                if isinstance(message, dict):
                    content = message.get("content")
                    if isinstance(content, str) and content.strip():
                        return content.strip()

    return str(response)


def generate_chat_completion(messages) -> dict:
    if not messages:
        raise ValueError("messages cannot be empty")

    last_message = messages[-1]
    message_content = getattr(last_message, "content", None)

    if message_content is None and isinstance(last_message, dict):
        message_content = last_message.get("content")

    if not isinstance(message_content, str) or not message_content.strip():
        raise ValueError("last message must contain text content")

    raw_response = infer(message_content)
    assistant_content = _extract_text_from_llm_response(raw_response)

    return {
        "choices": [
            {
                "message": {
                    "role": "assistant",
                    "content": assistant_content,
                }
            }
        ]
    }
