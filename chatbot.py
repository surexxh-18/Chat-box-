
from google import genai


class Chatbot:
    def __init__(self, config):
        self.config = config

        self.client = genai.Client(
            api_key=config.api_key
        )

        self.chat = self.client.chats.create(
            model=config.model_name
        )

    def get_response(self, message):
        try:
            response = self.chat.send_message(message)

            if response.text:
                return response.text

            return "Sorry, I could not generate a response."

        except Exception as error:
            error_text = str(error)

            if "API_KEY_INVALID" in error_text or "API key not valid" in error_text:
                return (
                    "Invalid Gemini API key. Please check your .env file "
                    "and generate a valid key from Google AI Studio."
                )

            if "429" in error_text:
                return "Gemini API quota or rate limit reached. Please try again later."

            return f"AI Error: {error_text}"
