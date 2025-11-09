import gradio as gr
import logging

from config.settings import AppConfig
from services.chat_service import ChatService


def main():
    try:
        config = AppConfig()

        chat_service = ChatService(api_key=config.api_key)

        def chat_fn(message, history):
            return chat_service.chat(message, history, model="gpt-5-nano")

        def chat_stream_fn(message, history):
            for chunk in chat_service.chat_stream(message, history, model="gpt-4o-mini"):
                yield chunk

        fn = chat_stream_fn if config.stream_mode else chat_fn

        logging.info(f"Launching Gradio app (stream_mode={config.stream_mode})")

        gr.ChatInterface(
            fn=fn,
            type="messages",
            title="AI Chat Assistant",
            description="Chat with your assistant (streaming or non-streaming mode).",
        ).launch(auth=(config.username, config.password))

    except ValueError as ve:
        logging.error(f"Configuration error: {ve}")
        print("Please check your .env configuration and try again.")

    except Exception as e:
        logging.exception(f"Unexpected error in app: {e}")
        print("Application crashed unexpectedly.")


if __name__ == "__main__":
    main()
