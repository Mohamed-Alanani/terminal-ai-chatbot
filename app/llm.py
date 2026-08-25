from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    AuthenticationError,
    OpenAI,
    RateLimitError,
)

from .config import OPENAI_API_KEY, MODEL_NAME


class LLMService:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def stream_response(self, messages: list[dict]):
        try:
            stream = self.client.responses.create(
                model=MODEL_NAME,
                input=messages,
                stream=True,
            )

            for event in stream:
                if event.type == "response.output_text.delta":
                    yield event.delta

        except AuthenticationError as error:
            raise RuntimeError(
                "Authentication failed. Check your API key."
            ) from error

        except RateLimitError as error:
            raise RuntimeError(
                "Rate limit reached. Please try again later."
            ) from error

        except APIConnectionError as error:
            raise RuntimeError(
                "Could not connect to the OpenAI API."
            ) from error

        except APIStatusError as error:
            raise RuntimeError(
                f"OpenAI API returned an error: {error.status_code}"
            ) from error

        except APIError as error:
            raise RuntimeError(
                f"OpenAI API error: {error}"
            ) from error