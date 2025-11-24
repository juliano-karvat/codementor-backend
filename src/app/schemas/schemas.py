from pydantic import BaseModel, EmailStr
from typing import List, Optional


# ================================
# USUÁRIO
# ================================

class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr


class UsuarioCreate(UsuarioBase):
    senha: str


class UsuarioRead(UsuarioBase):
    id: int

    model_config = {
        "from_attributes": True
    }


# ================================
# QUIZ
# ================================

class QuizBase(BaseModel):
    titulo: str
    tema_id: int


class QuizCreate(QuizBase):
    pass


class QuizRead(QuizBase):
    id: int

    model_config = {
        "from_attributes": True
    }


# ================================
# PERGUNTA
# ================================

class PerguntaBase(BaseModel):
    quiz_id: int
    enunciado: str


class PerguntaCreate(PerguntaBase):
    pass


class PerguntaRead(PerguntaBase):
    id: int

    model_config = {
        "from_attributes": True
    }


# ================================
# OPÇÃO
# ================================

class OpcaoBase(BaseModel):
    pergunta_id: int
    texto: str
    correta: bool = False


class OpcaoCreate(OpcaoBase):
    pass


class OpcaoRead(OpcaoBase):
    id: int

    model_config = {
        "from_attributes": True
    }


# ================================
# RESPOSTA
# ================================

class RespostaBase(BaseModel):
    usuario_id: int
    pergunta_id: int
    opcao_id: int


class ResponderInput(BaseModel):
    pergunta_id: int
    opcao_id: int


class RespostaRead(BaseModel):
    id: int
    usuario_id: int
    pergunta_id: int
    opcao_id: int
    correta: bool

    model_config = {
        "from_attributes": True
    }


# ================================
# DESEMPENHO
# ================================

class DesempenhoRead(BaseModel):
    id: int
    usuario_id: int
    tema_id: int
    total_perguntas: int
    acertos: int
    erros: int
    percentual_acertos: float

    model_config = {
        "from_attributes": True
    }


# ================================
# RECOMENDAÇÃO
# ================================

class RecomendacaoRead(BaseModel):
    id: int
    usuario_id: int
    tema_id: int
    material_id: int
    gerado_por: str

    model_config = {
        "from_attributes": True
    }


# ================================
# LOGIN
# ================================

class LoginSchema(BaseModel):
    email: EmailStr
    senha: str


# ================================
# IA
# ================================

class IAChatRequest(BaseModel):
    usuario_id: int
    tema_id: int
    mensagem: str


class IAChatResponse(BaseModel):
    resposta: str
    recomendacao: dict

# ================================
# Tema
# ================================

class TemaBase(BaseModel):
    nome: str
    descricao: str | None = None

class TemaCreate(TemaBase):
    pass

class TemaRead(TemaBase):
    id: int
    model_config = {"from_attributes": True}

