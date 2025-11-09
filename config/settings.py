import os
import logging
from dotenv import load_dotenv


class AppConfig:
    """Configuration class for environment and logging."""

    def __init__(self):
        load_dotenv(override=True)
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.username = os.getenv("GRADIO_USERNAME", "user")
        self.password = os.getenv("GRADIO_PASSWORD", "password")
        self.stream_mode: bool = os.getenv("STREAM_MODE", "true").lower() == "true"


        if not self.api_key:
            raise ValueError("OPENAI_API_KEY not found in .env")

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
        )
        logging.info(f"API key loaded (starts with {self.api_key[:8]})")
