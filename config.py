
import os
from pathlib import Path
from dataclasses import dataclass
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

# Always load .env from the project folder
load_dotenv(BASE_DIR / ".env", override=True)


@dataclass
class ChatbotConfig:
    api_key: str
    model_name: str = "gemini-3.8-flash"

    @classmethod
    def from_env(cls):
        api_key = os.getenv("GEMINI_API_KEY", "").strip()

        if not api_key:
            raise ValueError(
                "Missing GEMINI_API_KEY. Check D:\\chatbox\\.env"
            )

        return cls(
            api_key=api_key,
            model_name=os.getenv(
                "GEMINI_MODEL", "gemini-3.8-flash"
            ).strip()
        )
