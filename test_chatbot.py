"""Unit tests for main.py, chatbot.py, and config.py."""

from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

import chatbot
import config
import main


def test_login_rejects_empty_and_accepts_valid(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Empty usernames re-prompt; a valid username logs in and prints welcome text."""
    with patch("builtins.input", side_effect=["", "   ", "Sakthi"]):
        username = main.login()

    assert username == "Sakthi"
    captured = capsys.readouterr().out
    assert "Username cannot be empty. Try again." in captured
    assert (
        "\nWelcome Sakthi!\n"
        "You are now logged in to the AI Chatbot.\n"
    ) in captured


def test_main_continuous_chat_multiple_questions_and_exit(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Multiple consecutive questions run in one session and exit cleanly."""
    mock_bot = MagicMock()
    mock_bot.get_response.side_effect = [
        "Generative AI creates new content.",
        "1. Chatbots\n2. Code generation",
    ]

    inputs = [
        "Sakthi",
        "What is Generative AI?",
        "Give me two applications.",
        "exit",
    ]

    with (
        patch("builtins.input", side_effect=inputs),
        patch(
            "main.ChatbotConfig.from_env",
            return_value=config.ChatbotConfig(
                api_key="test-key", model_name="gemini-2.5-flash"
            ),
        ),
        patch("main.Chatbot", return_value=mock_bot),
    ):
        main.main()

    assert mock_bot.get_response.call_count == 2
    out = capsys.readouterr().out
    assert "PYTHON AI CHATBOT" in out
    assert "Welcome Sakthi!" in out
    assert "Generative AI creates new content." in out
    assert "1. Chatbots\n2. Code generation" in out
    assert "Thank you for using the chatbot, Sakthi!" in out
    assert "CHAT SESSION ENDED" in out


@pytest.mark.parametrize("exit_cmd", ["exit", "EXIT", "Exit", "  eXiT  "])
def test_exit_is_case_insensitive(exit_cmd: str) -> None:
    """Typing exit in any case ends the chat session."""
    mock_bot = MagicMock()
    with patch("builtins.input", side_effect=[exit_cmd]):
        main.start_chat("Sakthi", mock_bot)

    mock_bot.get_response.assert_not_called()


def test_empty_message_does_not_call_bot(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Empty messages prompt again without calling the AI."""
    mock_bot = MagicMock()
    mock_bot.get_response.return_value = "Hello!"

    with patch("builtins.input", side_effect=["   ", "Hi", "EXIT"]):
        main.start_chat("Sakthi", mock_bot)

    mock_bot.get_response.assert_called_once_with("Hi")
    out = capsys.readouterr().out
    assert "Please enter a message." in out
    assert "Hello!" in out


def test_chatbot_get_response_handles_errors() -> None:
    """Chatbot.get_response returns friendly messages on API errors."""
    mock_client = MagicMock()
    mock_chat = MagicMock()
    mock_chat.send_message.side_effect = [
        SimpleNamespace(text="Valid reply"),
        RuntimeError("API_KEY_INVALID"),
        RuntimeError("429 Too Many Requests"),
    ]
    mock_client.chats.create.return_value = mock_chat

    with patch("chatbot.genai.Client", return_value=mock_client):
        bot = chatbot.Chatbot(
            config.ChatbotConfig(api_key="test-key", model_name="gemini-2.5-flash")
        )

    assert bot.get_response("Hi") == "Valid reply"
    assert "Invalid Gemini API key" in bot.get_response("Hi")
    assert "quota or rate limit reached" in bot.get_response("Hi")
