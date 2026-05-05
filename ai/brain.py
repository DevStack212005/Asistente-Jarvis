from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def think(text, memory):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Eres Jarvis, un asistente de PC inteligente."},
            {"role": "user", "content": f"""
Usuario: {text}
Memoria: {memory}

Responde SOLO en este formato:

[ACTION] comando
[TEXT] respuesta normal
"""}
        ]
    )

    return response.choices[0].message.content