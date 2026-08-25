from .conversation import Conversation
from .llm import LLMService


def main():
    conversation = Conversation()
    llm = LLMService()

    print("Terminal AI Chatbot")
    print("Type 'exit' to quit.")
    print()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if not user_input:
            continue

        conversation.add_user_message(user_input)

        try:
            print("AI: ", end="", flush=True)

            full_response = ""

            for chunk in llm.stream_response(
                conversation.get_messages()
            ):
                print(chunk, end="", flush=True)
                full_response += chunk

            print()
            print()

            conversation.add_assistant_message(full_response)

        except RuntimeError as error:
            print(f"\nError: {error}")
            print()


if __name__ == "__main__":
    main()