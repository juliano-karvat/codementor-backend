# src/app/services/ai_agent_openai.py

from openai import OpenAI
from src.app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

def openai_chat(prompt: str, model: str = "gpt-4o-mini", temperature: float = 0.2):
    """
    Chamada simples ao OpenAI Chat completions.
    """
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=800
    )
    # compatibilidade: retorna string
    try:
        return resp.choices[0].message["content"]
    except Exception:
        return str(resp)
