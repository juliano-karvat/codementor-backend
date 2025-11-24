📄 CONTRATO DA API — CodeMentor AI
FastAPI • JSON • REST • v1

Base URL:

http://127.0.0.1:8000/api/v1


Autenticação básica por JWT (somente login exige), mas endpoints ainda não estão protegidos (pode adicionar no futuro).

🔐 1. AUTENTICAÇÃO
POST /auth/register

Criar usuário

Body (JSON):
{
  "nome": "Juliano",
  "email": "juliano@email.com",
  "senha": "123456"
}

Retorno 200:
{
  "id": 1,
  "nome": "Juliano",
  "email": "juliano@email.com"
}

Possíveis erros:

400 – e-mail já cadastrado

POST /auth/login

Autenticação + geração de token JWT

Body:
{
  "email": "juliano@email.com",
  "senha": "123456"
}

Retorno 200:
{
  "access_token": "...jwt...",
  "token_type": "bearer"
}

Erros:

400 – credenciais inválidas

📚 2. TEMAS
POST /temas

Criar tema

Body:
{
  "nome": "Matemática",
  "descricao": "Aprenda álgebra e equações"
}

Resposta:
{
  "id": 1,
  "nome": "Matemática",
  "descricao": "Aprenda álgebra e equações"
}

GET /temas

Lista todos os temas

Resposta:
[
  {
    "id": 1,
    "nome": "Matemática",
    "descricao": "Aprenda álgebra..."
  }
]

GET /temas/{id}

Retorna 1 tema

DELETE /temas/{id}
📝 3. QUIZZES
POST /quizzes

Criar um quiz

Body:
{
  "titulo": "Quiz de Equações",
  "tema_id": 1
}

Resposta:
{
  "id": 1,
  "titulo": "Quiz de Equações",
  "tema_id": 1
}

Erros:

400 — tema inexistente

GET /quizzes

Lista todos

GET /quizzes/{id}
DELETE /quizzes/{id}
❓ 4. PERGUNTAS
POST /perguntas

Criar pergunta

Body:
{
  "quiz_id": 1,
  "enunciado": "Quanto é 2+2?"
}

GET /perguntas/quiz/{quiz_id}

Lista perguntas do quiz

DELETE /perguntas/{id}
🔘 5. OPÇÕES
POST /opcoes

Criar opção

Body:
{
  "pergunta_id": 1,
  "texto": "4",
  "correta": true
}

GET /opcoes/pergunta/{id}
DELETE /opcoes/{id}
🧪 6. RESPOSTAS
POST /respostas/{usuario_id}

Registrar uma resposta de quiz

Body:
{
  "pergunta_id": 1,
  "opcao_id": 2
}

Resposta:
{
  "id": 10,
  "usuario_id": 1,
  "pergunta_id": 1,
  "opcao_id": 2,
  "correta": true
}

Erros:

opção inexistente

opção não pertence à pergunta

GET /respostas/{usuario_id}

Lista respostas do aluno

📊 7. DESEMPENHO
GET /desempenho/{usuario_id}

Exemplo:

[
  {
    "id": 1,
    "usuario_id": 1,
    "tema_id": 1,
    "total_perguntas": 4,
    "acertos": 3,
    "erros": 1,
    "percentual_acertos": 0.75
  }
]

📎 8. RECOMENDAÇÕES
GET /recomendacao/{usuario_id}
📚 9. MATERIAIS DE ESTUDO
GET /materiais/{tema_id}

Retorna lista de materiais daquele tema.

🤖 10. INTELIGÊNCIA ARTIFICIAL
POST /ia/chat

Chat com IA (OpenAI)

Query params:
?usuario_id=1&tema_id=1&mensagem=Explique+Bhaskara

Resposta:
{
  "resposta": "Texto gerado pela IA...",
  "recomendacao": {
    "tema_id": 1,
    "material_id": 3
  },
  "materiais": [
    {
      "id": 3,
      "titulo": "Vídeo de Bhaskara"
    }
  ]
}

POST /ia/chat/local

Mesma coisa, mas usando modelo local FLAN-T5

GET /ia/explain?topic=Equações
POST /ia/quiz?topic=Python

Retorno:

[
  {
    "pergunta": "O que é uma variável?",
    "opcoes": ["..."],
    "correta": 0
  }
]

📊 11. DASHBOARD
GET /dashboard/{usuario_id}

Exemplo:

{
  "usuario_id": 1,
  "desempenhos": [
    {
      "tema_id": 1,
      "percentual": 0.75,
      "acertos": 3,
      "erros": 1
    }
  ],
  "recomendacoes": [
    {
      "tema_id": 1,
      "material_id": 2
    }
  ]
}