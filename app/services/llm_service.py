from openai import OpenAI
from app.config import OPENROUTER_API_KEY

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

def generate_reply(message: str):

    completion = client.chat.completions.create(
        model="openrouter/owl-alpha",
        messages=[
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return completion.choices[0].message.content