import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


class LLMConnectionError(Exception):
    pass


API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.1-flash-lite"
)


if not API_KEY:
    client = None
else:
    client = genai.Client(
        api_key=API_KEY
    )


def chat_completion(
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.2
):

    if client is None:
        raise LLMConnectionError(
            "GEMINI_API_KEY missing"
        )


    try:

        response = client.models.generate_content(
            model=MODEL,
            contents=[
                {
                    "role": "user",
                    "parts": [
                        {
                            "text":
                            system_prompt
                            +
                            "\n\n"
                            +
                            user_prompt
                        }
                    ]
                }
            ],
            config={
                "temperature": temperature
            }
        )


        return response.text


    except Exception as e:

        raise LLMConnectionError(
            f"Gemini API failed: {str(e)}"
        )