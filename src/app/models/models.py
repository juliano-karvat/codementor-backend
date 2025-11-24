from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    Float,
    Enum,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from datetime import datetime
from src.app.db.base import Base
import enum


# ============================================
# ENUM — Tipo de Material
# ============================================

class TipoMaterialEnum(str, enum.Enum):
    video = "video"
    pdf = "pdf"
    link = "link"


# ============================================
# USUARIO
# ============================================

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, nullable=False)
    senha_hash = Column(String(255), nullable=False)

    criado_em = Column(DateTime, default=datetime.utcnow)
    atualizado_em = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # relações
    respostas = relationship("Resposta", back_populates="usuario", cascade="all, delete")
    desempenhos = relationship("Desempenho", back_populates="usuario", cascade="all, delete")
    recomendacoes = relationship("Recomendacao", back_populates="usuario", cascade="all, delete")


# ============================================
# TEMA
# ============================================

class Tema(Base):
    __tablename__ = "temas"

    id = Column(Integer, primary_key=True)
    nome = Column(String(200), nullable=False)
    descricao = Column(Text)

    quizzes = relationship("Quiz", back_populates="tema", cascade="all, delete")
    materiais = relationship("MaterialEstudo", back_populates="tema", cascade="all, delete")
    recomendacoes = relationship("Recomendacao", back_populates="tema", cascade="all, delete")
    desempenhos = relationship("Desempenho", back_populates="tema", cascade="all, delete")


# ============================================
# MATERIAL DE ESTUDO
# ============================================

class MaterialEstudo(Base):
    __tablename__ = "materiais_estudo"

    id = Column(Integer, primary_key=True)
    titulo = Column(String(255), nullable=False)
    descricao = Column(Text)
    tipo_material = Column(Enum(TipoMaterialEnum), nullable=False)
    url = Column(String(500), nullable=False)

    tema_id = Column(Integer, ForeignKey("temas.id"), nullable=False)
    criado_em = Column(DateTime, default=datetime.utcnow)

    tema = relationship("Tema", back_populates="materiais")
    recomendacoes = relationship("Recomendacao", back_populates="material", cascade="all, delete")


# ============================================
# QUIZ
# ============================================

class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True)
    titulo = Column(String(255), nullable=False)

    tema_id = Column(Integer, ForeignKey("temas.id"), nullable=False)
    criado_em = Column(DateTime, default=datetime.utcnow)

    tema = relationship("Tema", back_populates="quizzes")
    perguntas = relationship("Pergunta", back_populates="quiz", cascade="all, delete")


# ============================================
# PERGUNTA
# ============================================

class Pergunta(Base):
    __tablename__ = "perguntas"

    id = Column(Integer, primary_key=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    enunciado = Column(Text, nullable=False)

    quiz = relationship("Quiz", back_populates="perguntas")
    opcoes = relationship("Opcao", back_populates="pergunta", cascade="all, delete")
    respostas = relationship("Resposta", back_populates="pergunta", cascade="all, delete")


# ============================================
# OPÇÃO
# ============================================

class Opcao(Base):
    __tablename__ = "opcoes"

    id = Column(Integer, primary_key=True)
    pergunta_id = Column(Integer, ForeignKey("perguntas.id"), nullable=False)

    texto = Column(String(500), nullable=False)
    correta = Column(Boolean, default=False)

    pergunta = relationship("Pergunta", back_populates="opcoes")
    respostas = relationship("Resposta", back_populates="opcao", cascade="all, delete")


# ============================================
# RESPOSTA DO ALUNO
# ============================================

class Resposta(Base):
    __tablename__ = "respostas"

    id = Column(Integer, primary_key=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    pergunta_id = Column(Integer, ForeignKey("perguntas.id"), nullable=False)
    opcao_id = Column(Integer, ForeignKey("opcoes.id"), nullable=False)

    correta = Column(Boolean, nullable=False)
    respondido_em = Column(DateTime, default=datetime.utcnow)

    usuario = relationship("Usuario", back_populates="respostas")
    pergunta = relationship("Pergunta", back_populates="respostas")
    opcao = relationship("Opcao", back_populates="respostas")


# ============================================
# DESEMPENHO
# ============================================

class Desempenho(Base):
    __tablename__ = "desempenhos"

    id = Column(Integer, primary_key=True)

    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    tema_id = Column(Integer, ForeignKey("temas.id"), nullable=False)

    total_perguntas = Column(Integer, default=0)
    acertos = Column(Integer, default=0)
    erros = Column(Integer, default=0)
    percentual_acertos = Column(Float, default=0.0)

    atualizado_em = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    usuario = relationship("Usuario", back_populates="desempenhos")
    tema = relationship("Tema", back_populates="desempenhos")


# ============================================
# RECOMENDAÇÃO
# ============================================

class Recomendacao(Base):
    __tablename__ = "recomendacoes"

    id = Column(Integer, primary_key=True)

    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    tema_id = Column(Integer, ForeignKey("temas.id"), nullable=False)
    material_id = Column(Integer, ForeignKey("materiais_estudo.id"), nullable=False)

    gerado_por = Column(String(50), default="regra")
    criado_em = Column(DateTime, default=datetime.utcnow)

    usuario = relationship("Usuario", back_populates="recomendacoes")
    tema = relationship("Tema", back_populates="recomendacoes")
    material = relationship("MaterialEstudo", back_populates="recomendacoes")
