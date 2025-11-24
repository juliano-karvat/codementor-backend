# 📘 CodeMentor AI  
### Sistema Inteligente de Recomendação Educacional  
### FastAPI • Python • OpenAI • Transformers • PostgreSQL

---

## 📌 Visão Geral

O **CodeMentor AI** é uma plataforma educacional que identifica as dificuldades do aluno através de quizzes e gera recomendações inteligentes de estudo, combinando:

- ✔ Motor de recomendação baseado em **regras**  
- ✔ IA conversacional estilo ChatGPT (OpenAI ou modelo local)  
- ✔ Geração de explicações passo a passo  
- ✔ Criação automática de quizzes personalizados  
- ✔ Dashboard de desempenho do aluno  

Projeto desenvolvido para o **Projeto Integrador – UNIPAR**.

---

## 🚀 Tecnologias Utilizadas

- **Python 3.11**
- **FastAPI**
- **Uvicorn**
- **SQLAlchemy**
- **PostgreSQL**
- **Transformers (inferência local FLAN-T5)**
- **OpenAI API**
- **Pydantic v2**
- **Swagger / OpenAPI**

---

## 📂 Estrutura do Projeto

project/
│── src/
│ └── app/
│ ├── api/
│ │ ├── routers/
│ │ │ ├── auth.py
│ │ │ ├── quizzes.py
│ │ │ ├── perguntas.py
│ │ │ ├── opcoes.py
│ │ │ ├── respostas.py
│ │ │ ├── desempenho.py
│ │ │ ├── recomendacao.py
│ │ │ └── ia.py ← IA (ChatGPT / Local)
│ │ └── api_v1.py
│ ├── core/
│ ├── crud/
│ ├── db/
│ ├── models/
│ ├── schemas/
│ └── services/
│ ├── ai_agent.py
│ ├── ai_agent_openai.py
│ ├── ai_agent_local.py
│ └── ia_service.py
│
├── context_memory/ ← Memória persistente da IA
├── .env ← Configuração sensível (ignorada pelo Git)
├── requirements.txt
├── README.md
└── .gitignore


---

## 🔧 Configuração

### 1️⃣ Criar arquivo `.env`

DATABASE_URL=postgresql://postgres:123@localhost:5432/codementor
SECRET_KEY=supersecreto123
ACCESS_TOKEN_EXPIRE_MINUTES=10080
API_V1_STR=/api/v1

OPENAI_API_KEY=sk-xxxxxxxxx


---

## ▶️ Como Rodar o Projeto

### 1. Instalar dependências:
```bash
pip install -r requirements.txt

Rodar API:
uvicorn src.app.main:app --reload

Abrir Swagger:
http://127.0.0.1:8000/docs


---
👥 Autores
---
Juliano Augusto Albino Karvat

Henrique Akira Algalarrondo Brizzi Yaedu

Orientador: Patrick José Cardoso
UNIPAR – 2025


📄 Licença
Este projeto é exclusivo para fins acadêmicos.