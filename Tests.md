🧪 Testes Manuais via Swagger (COMPLETO)

A seguir estão todos os testes manuais, em ordem, para validar o backend completo.

🟦 1. Usuários (Auth)
✔ Registrar

POST /auth/register

{
  "nome": "Juliano",
  "email": "juliano@test.com",
  "senha": "123"
}

✔ Login

POST /auth/login

{
  "email": "juliano@test.com",
  "senha": "123"
}


Resposta:

{
  "access_token": "jwt...",
  "token_type": "bearer"
}

🟩 2. Temas
✔ Criar Tema

POST /temas/

{
  "nome": "Matemática",
  "descricao": "Álgebra, equações, funções"
}

✔ Listar Temas

GET /temas/

✔ Obter Tema

GET /temas/1

🟧 3. Quizzes
✔ Criar Quiz

POST /quizzes/

{
  "titulo": "Quiz de Equações",
  "tema_id": 1
}

✔ Listar quizzes

GET /quizzes/

🟨 4. Perguntas
✔ Criar pergunta

POST /perguntas/

{
  "quiz_id": 1,
  "enunciado": "Quanto é 2 + 2?"
}

🟪 5. Opções
✔ Criar opção

POST /opcoes/

{
  "pergunta_id": 1,
  "texto": "4",
  "correta": true
}

🟥 6. Responder Quiz
✔ Enviar resposta

POST /respostas/1

{
  "pergunta_id": 1,
  "opcao_id": 1
}


Resposta:

{
  "id": 1,
  "usuario_id": 1,
  "pergunta_id": 1,
  "opcao_id": 1,
  "correta": true
}

🟫 7. Desempenho
✔ Ver desempenho por usuário

GET /desempenho/1

🟪 8. Materiais recomendados
✔ Buscar materiais por tema

GET /materiais/1

🟧 9. Recomendações
✔ Buscar recomendações do usuário

GET /recomendacao/1

🤖 10. Inteligência Artificial
🧠 Explicações

GET /ia/explain?topic=Equações

🧠 Chat (OpenAI)

POST /ia/chat?usuario_id=1&tema_id=1&mensagem=Explique%20equações%20do%20segundo%20grau

Resposta:

{
  "resposta": "... explicação completa ...",
  "recomendacao": {...},
  "materiais": [...]
}

🧠 Chat (Modelo Local – Transformers)

POST /ia/chat/local?usuario_id=1&tema_id=1&mensagem=Explique%20frações

🧠 Geração Automática de Quiz

POST /ia/quiz?topic=Matemática&num=5

Retorno:

{
  "titulo": "Quiz sobre Matemática",
  "perguntas": [...]
}

🧠 Funcionamento da IA (Interno)

O sistema usa:

🔹 1. Modelo OpenAI (GPT-4o-mini)

Para:

Explicações complexas

Chat interativo

Geração de quizzes

🔹 2. IA Local (Transformers – FLAN-T5)

Para ambientes sem internet.

🔹 3. Motor de Regras

Se desempenho < 50% → gerar recomendação

Se tema tem novos materiais → sugerir

🔹 4. Memória de Conversa Persistente

Guardada em /context_memory/usuario_{id}.json.