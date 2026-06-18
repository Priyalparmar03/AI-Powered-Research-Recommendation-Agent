import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "llama-3.3-70b-versatile"
)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


class LLMService:

    @staticmethod
    def generate(
        prompt: str,
        temperature: float = 0.3,
        max_tokens: int = 4000
    ):

        response = client.chat.completions.create(
            model=MODEL_NAME,
            temperature=temperature,
            max_tokens=max_tokens,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a senior AI strategy consultant."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content