# src/app/services/ai_agent.py

import json
import os


CONTEXT_DIR = "context_memory"
os.makedirs(CONTEXT_DIR, exist_ok=True)


# ----------------------
# 1) CONTEXTO PERSISTENTE
# ----------------------

def _contexto_path(usuario_id: int, tema_id: int):
    return os.path.join(CONTEXT_DIR, f"contexto_{usuario_id}_{tema_id}.json")


def carregar_contexto(usuario_id: int, tema_id: int):
    """
    Carrega o histórico da conversa do usuário.
    """
    path = _contexto_path(usuario_id, tema_id)

    if not os.path.exists(path):
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def salvar_contexto(usuario_id: int, tema_id: int, contexto):
    """
    Salva o histórico acumulado da conversa.
    """
    path = _contexto_path(usuario_id, tema_id)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(contexto, f, indent=4, ensure_ascii=False)


# ----------------------
# 2) AGENTE IA ESTILO ChatGPT
# ----------------------

def gerar_resposta_ia(mensagem_usuario: str, desempenho=None, recomendacao=None):
    """
    IA conversacional simples que tenta simular ChatGPT para educação.
    Pode ser expandida depois com API externa.
    """

    resposta = []

    resposta.append("💬 *Análise da sua pergunta:*")
    resposta.append(f"Você perguntou: **{mensagem_usuario}**")

    # informações de desempenho (quando disponível)
    if desempenho:
        resposta.append(
            f"\n📊 Seu desempenho atual no tema: **{desempenho.percentual_acertos}% de acertos**."
        )

    # recomendações baseadas em regras
    if recomendacao and "materiais_recomendados" in recomendacao:
        resposta.append("\n📚 Com base no seu desempenho, recomendo estudar:")

        for mat in recomendacao["materiais_recomendados"]:
            resposta.append(f"- {mat.titulo} ({mat.tipo_material})")

    # fallback — IA conversa naturalmente
    resposta.append(
        "\nSe quiser, posso te explicar o conteúdo, gerar exemplos ou criar novos quizzes para você praticar!"
    )

    return "\n".join(resposta)
