# src/app/services/rules_recommender.py

from sqlalchemy.orm import Session

from src.app.crud import desempenho as crud_desempenho
from src.app.crud import materialestudo as crud_materiais
from src.app.crud import recomendacao as crud_recomendacao


def gerar_recomendacao_regra(db: Session, usuario_id: int, tema_id: int):
    """
    Motor de recomendação baseado em regras simples.

    Regra:
    - Se percentual_acertos < 50%, recomendar materiais do mesmo tema.
    """

    desempenho = crud_desempenho.get_by_usuario_tema(
        db=db,
        usuario_id=usuario_id,
        tema_id=tema_id
    )

    if not desempenho:
        return {"erro": "Nenhum desempenho encontrado para esse usuário e tema."}

    # REGRAS
    if desempenho.percentual_acertos < 50:
        materiais = crud_materiais.get_by_tema(db, tema_id)

        recomendacoes_salvas = []

        for mat in materiais:
            rec = crud_recomendacao.create(
                db=db,
                usuario_id=usuario_id,
                tema_id=tema_id,
                material_id=mat.id,
                gerado_por="regra"
            )
            recomendacoes_salvas.append(rec)

        return {
            "mensagem": "Recomendação gerada por regra (acertos < 50%).",
            "materiais_recomendados": materiais,
            "percentual_acertos": desempenho.percentual_acertos
        }

    return {
        "mensagem": "Desempenho satisfatório. Nenhuma recomendação necessária.",
        "percentual_acertos": desempenho.percentual_acertos,
    }


# Alias para compatibilidade com IA
gerar_recomendacao_por_regras = gerar_recomendacao_regra
