
from config import ChatbotConfig
from chatbot import Chatbot


def login():
    print("=" * 45)
    print("          PYTHON AI CHATBOT")
    print("=" * 45)

    while True:
        username = input("\nEnter your name: ").strip()

        if username:
            print(f"\nWelcome {username}!")
            print("You are now logged in to the AI Chatbot.")
            return username

        print("Username cannot be empty. Try again.")


def start_chat(username, bot):
    print("\nAsk me anything. Type 'exit' to quit.\n")

    while True:
        try:
            message = input(f"{username}: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nChat interrupted.")
            break

        if message.lower() == "exit":
            break

        if not message:
            print("Please enter a message.")
            continue

        print("\nAI:")
        answer = bot.get_response(message)
        print(answer)
        print()


def main():
    username = login()

    try:
        config = ChatbotConfig.from_env()
        bot = Chatbot(config)

        start_chat(username, bot)

    except ValueError as error:
        print(f"\nConfiguration error: {error}")

    except Exception as error:
        print(f"\nApplication error: {error}")

    finally:
        print(f"\nThank you for using the chatbot, {username}!")
        print("\n" + "=" * 45)
        print("          CHAT SESSION ENDED")
        print("=" * 45)


if __name__ == "__main__":
    main()
