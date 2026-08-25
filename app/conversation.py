from .config import SYSTEM_PROMPT


class Conversation:
    def __init__(self):
        self._messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            }
        ]

    def add_user_message(self, content: str) -> None:
        self._messages.append(
            {
                "role": "user",
                "content": content,
            }
        )

    def add_assistant_message(self, content: str) -> None:
        self._messages.append(
            {
                "role": "assistant",
                "content": content,
            }
        )

    def get_messages(self) -> list[dict]:
        return self._messages.copy()