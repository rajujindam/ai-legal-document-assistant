from openai import OpenAI
import os

def summarize_with_gpt(text: str):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY not set")

    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You are a legal assistant. Summarize the legal document clearly and concisely."
            },
            {
                "role": "user",
                "content": text[:6000]
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
