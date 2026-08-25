import os

from dotenv import load_dotenv


load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MODEL_NAME = os.getenv(
    "OPENAI_MODEL",
    "gpt-5-mini",
)

SYSTEM_PROMPT = """
You are a helpful AI assistant.

Your responsibilities:
- Give clear and accurate answers.
- Explain technical concepts simply.
- Avoid making up information.
- Ask for clarification when necessary.
""".strip()


if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY is missing. "
        "Create a .env file and add your API key."
    )