# src/app/services/ai_service.py

from typing import List, Dict, Any
from sqlalchemy.orm import Session

from src.app.services.rules_recommender import gerar_recomendacao_por_regras
from src.app.services.ai_agent_openai import openai_chat
from src.app.services.ai_agent_local import local_generate
from src.app.crud import desempenho as crud_desempenho
from src.app.crud import materialestudo as crud_materiais

# --- Helper: montar prompt para explicação passo a passo
def _build_step_by_step_prompt(topic: str, difficulty_hint: str = None):
    prompt = f"Explique passo a passo o tópico: {topic}.\n"
    prompt += "Use uma linguagem simples, dê exemplos práticos e exercícios curtos ao final.\n"
    if difficulty_hint:
        prompt += f"Considere que o aluno tem dificuldade: {difficulty_hint}.\n"
    prompt += "Forneça pelo menos 4 passos e um pequeno exercício com solução.\n"
    return prompt

# --- Geração explicações passo-a-passo
def gerar_explicacao_passos(topic: str, backend: str = "openai") -> str:
    prompt = _build_step_by_step_prompt(topic)
    if backend == "local":
        return local_generate(prompt, max_length=512)
    return openai_chat(prompt, temperature=0.2)

# --- Gerar quiz automático simples a partir de um tópico
def gerar_quiz_automatico(topic: str, num_perguntas: int = 5, backend: str = "openai") -> Dict[str, Any]:
    """
    Retorna estrutura:
    { "titulo": "...", "perguntas": [ { "enunciado": "", "opcoes": [ {"texto": "", "correta": bool}, ... ] }, ... ] }
    """
    # prompt simples: gerar múltipla escolha com 4 opcoes cada (marcar correta)
    prompt = (
        f"Crie um quiz de {num_perguntas} perguntas de múltipla escolha sobre '{topic}'.\n"
        "Cada pergunta deve ter 4 opções e identifique a opção correta.\n"
        "Resposta no formato JSON com campos: titulo, perguntas (lista), cada pergunta: enunciado, opcoes: lista de {texto, correta}.\n"
    )

    raw = openai_chat(prompt) if backend != "local" else local_generate(prompt, max_length=1024)

    # tentar parsear JSON; se falhar, retornar texto bruto em 'raw'
    import json
    try:
        data = json.loads(raw)
        return data
    except Exception:
        # fallback: retornar um quiz simples gerado manualmente
        return {"titulo": f"Quiz sobre {topic} (fallback)", "raw": raw}

# --- Endpoint-level helper: processar mensagem IA para usuário/tema
def processar_mensagem_ia(db: Session, usuario_id: int, tema_id: int, mensagem: str, backend: str = "openai"):
    # pegar desempenho
    desempenho = crud_desempenho.get_by_usuario_tema(db=db, usuario_id=usuario_id, tema_id=tema_id)

    # pegar materiais do tema
    materiais = crud_materiais.get_by_tema(db=db, tema_id=tema_id)

    # gerar recomendação por regras
    recomendacao = gerar_recomendacao_por_regras(db=db, usuario_id=usuario_id, tema_id=tema_id)

    # montar prompt conversacional com contexto mínimo
    prompt = (
        f"Você é um tutor chamado CodeMentor AI.\n"
        f"O aluno diz: {mensagem}\n"
        f"Resumo de desempenho: {desempenho.acertos if desempenho else 0} acertos, "
        f"{desempenho.erros if desempenho else 0} erros, percentual: {desempenho.percentual_acertos if desempenho else 0}\n"
        f"Recomendação por regra: {recomendacao}\n"
        "Responda de forma didática, passo a passo se necessário, e forneça 1 atividade prática curta no final."
    )

    if backend == "local":
        resposta = local_generate(prompt, max_length=512)
    else:
        resposta = openai_chat(prompt, temperature=0.2)

    return {
        "resposta": resposta,
        "recomendacao": recomendacao,
        "materiais": [m.titulo for m in materiais]
    }
