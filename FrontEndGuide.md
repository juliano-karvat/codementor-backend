🎨 Guia para o Frontend — CodeMentor AI

Este guia explica como consumir a API, como montar os fluxos, como estruturar o frontend e como integrar com o Figma.

Serve como manual oficial para o desenvolvimento da interface.

🚀 1. Stack Recomendado

Seu colega pode usar qualquer tecnologia, mas recomendo:

🔥 Opção 1 — React + Vite (mais rápido)
🎯 Opção 2 — Next.js 14 App Router (recomendado para futuro deploy)
🧩 UI: TailwindCSS ou Material UI
🔑 2. Fluxos Principais do Sistema (Frontend)

O frontend deve implementar:

1. Cadastro / Login

/auth/register

/auth/login

Armazenar token JWT no localStorage

2. Seleção de Tema

/temas

Usuário escolhe um tema → entra no módulo.

3. Materiais de Estudo

/materiais/{tema_id}

4. Quizzes

/quizzes

/perguntas/quiz/{id}

/opcoes/pergunta/{id}

/respostas/{usuario_id} (enviar respostas)

5. Dashboard

/dashboard/{usuario_id}

6. IA / Chat

/ia/chat (IA OpenAI)

/ia/chat/local (IA local)

/ia/explain

/ia/quiz

🔌 3. Como consumir a API (padrão)
Base URL:
http://127.0.0.1:8000/api/v1

Exemplo de chamada com Token:
const token = localStorage.getItem("token");

fetch("http://127.0.0.1:8000/api/v1/temas", {
  headers: {
    "Authorization": `Bearer ${token}`
  }
});

👤 4. Fluxo Completo do Usuário – Passo a Passo
🔹 1. Tela de Cadastro
POST /auth/register

Body:

{
  "nome": "juliano",
  "email": "teste@email.com",
  "senha": "123"
}

🔹 2. Tela de Login
POST /auth/login

Retorno:

{
  "access_token": "jwt-token",
  "token_type": "bearer"
}


Frontend deve fazer:

localStorage.setItem("token", data.access_token)
localStorage.setItem("usuario_id", decoded.id)  // se quiser decodificar o JWT

🔹 3. Tela de Temas
GET /temas → lista
[
  { "id": 1, "nome": "Matemática" },
  { "id": 2, "nome": "Português" }
]


usuário clica → abre o tema.

🔹 4. Tela do Tema Selecionado
Deve exibir:

✔ Materiais de estudo
✔ Quizzes
✔ Chat com IA
✔ Desempenho

Chamadas:

/materiais/{tema_id}

/quizzes?tema_id=X (listar somente se você quiser filtrar)

/desempenho/{usuario_id}

/ia/chat

/ia/explain

/ia/quiz

🧠 5. Tela de Chat IA
Endpoint:
POST /ia/chat?usuario_id=1&tema_id=1&mensagem=Oi


Retorno:

{
  "resposta": "texto gerado pela IA",
  "recomendacao": {...},
  "materiais": [...]
}


Frontend deve:

adicionar isso ao chat

exibir nova recomendação quando existir

Exemplo:

const response = await fetch(
  `${API}/ia/chat?usuario_id=${id}&tema_id=${tema}&mensagem=${encodeURIComponent(msg)}`,
  { method: "POST" }
)
const data = await response.json()
setChat([...chat, { autor:"AI", msg:data.resposta }])

📝 6. Tela de Quiz
1. Carregar perguntas:
GET /perguntas/quiz/{quiz_id}

2. Carregar opções:
GET /opcoes/pergunta/{pergunta_id}

Quando o aluno responde:
POST /respostas/{usuario_id}

Body:

{
  "pergunta_id": 2,
  "opcao_id": 8
}


Retorno:

{
  "correta": true
}

Frontend deve:

exibir feedback

ir para próxima pergunta

ao fim → trazer performance com /desempenho/{usuario_id}

📊 7. Tela Dashboard
GET /dashboard/{usuario_id}

Frontend exibe:

✔ Porcentagem por tema
✔ Gráfico de acertos x erros
✔ Lista de recomendações pendentes

💾 8. Armazenamento recomendado no Frontend

Use:

localStorage
token
usuario_id
tema_selecionado

sessionStorage
estado_do_quiz
chat_history (opcional)

🎨 9. Conexão com o Figma

Se a pasta figma-exports contém:

SVG

PNG

JSON (componentes)

Então o frontend deve organizar assim:

src/
  assets/
    figma/
      icons/
      components/
      illustrations/


E importar normalmente:

import Logo from "../assets/figma/logo.svg";