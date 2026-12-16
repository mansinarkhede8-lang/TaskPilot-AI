
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()


def get_client():
    """Create a Gemini API client."""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing.")

    return genai.Client(api_key=api_key)


def ask_llm(prompt: str) -> str:
    """Send a prompt to Gemini and return its response."""

    client = get_client()

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text or "No response received."

