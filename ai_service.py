import os
from groq import Groq

def get_ai_response(message: str) -> str:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile").strip()
    if not api_key or api_key == "paste_your_groq_api_key_here":
        raise ValueError("Groq API key is missing. Add it to the .env file.")

    client = Groq(api_key=api_key)
    result = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": (
                "You are a careful AI Healthcare Information Assistant. "
                "Provide general health and wellness information in plain language. "
                "Do not diagnose, prescribe medicines, or replace a clinician. "
                "Encourage users to consult a qualified healthcare professional. "
                "For potentially urgent symptoms, advise immediate medical care."
            )},
            {"role": "user", "content": message},
        ],
        temperature=0.4,
        max_tokens=700,
    )
    return result.choices[0].message.content.strip()
