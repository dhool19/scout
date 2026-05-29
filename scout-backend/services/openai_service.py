from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_MODEL = "gpt-4.1-mini"

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_openai(system_prompt: str, user_prompt: str):
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.choices[0].message.content