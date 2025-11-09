from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
import logging


class ChatService:
    """Handles communication with OpenAI models."""

    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.system_message = "You are a helpful assistant."

    """Basic chat without streaming"""
    def chat(self, message, history, model):
        logging.info(f"Chat (model={model})")

        history = [{"role": h["role"], "content": h["content"]} for h in history]
        messages: list[ChatCompletionMessageParam] = (
            [{"role": "system", "content": self.system_message}]
            + history
            + [{"role": "user", "content": message}]
        )

        response = self.client.chat.completions.create(model=model, messages=messages)
        return response.choices[0].message.content

    """Streaming chat generator"""
    def chat_stream(self, message, history, model):
        logging.info(f"Streaming chat (model={model})")

        history = [{"role": h["role"], "content": h["content"]} for h in history]
        messages = (
            [{"role": "system", "content": self.system_message}]
            + history
            + [{"role": "user", "content": message}]
        )

        stream = self.client.chat.completions.create(model=model, messages=messages, stream=True)
        response = ""
        for chunk in stream:
            response += chunk.choices[0].delta.content or ""
            yield response
