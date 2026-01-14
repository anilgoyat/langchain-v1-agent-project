from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()


def get_model(provider: str = "google"):
    if provider == "google":
        return init_chat_model(
            "google_genai:gemini-flash-latest",
            temperature=0
        )

    if provider == "groq":
        return init_chat_model(
            "groq:llama-3.1-8b-instant",
            temperature=0
        )

    raise ValueError("Invalid provider: use 'google' or 'groq'")
