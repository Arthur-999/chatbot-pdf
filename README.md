# 📄 Chatbot PDF/TXT com LangChain + Ollama

 Este projeto é um chatbot capaz de **ler arquivos PDF e   TXT**, criar embeddings e responder perguntas sobre o  conteúdo dos documentos.  
 Ele utiliza **LangChain**, **FAISS** e o modelo  **Ollama**.
 ---

 ## 🚀 Funcionalidades
 - Lê automaticamente todos os arquivos `.pdf` e `.txt`  da  pasta `inputs`.
 - Gera um **resumo inicial** dos documentos carregados.
 - Responde perguntas sobre o conteúdo em **Português**.
 - Respostas organizadas em **tópicos/bullet points**.
 - Interface colorida no terminal com `colorama`.

 ---

 ## 📦 Requisitos
 - Python 3.10+
 - Bibliotecas:
  ```bash
  pip install langchain langchain-community langchain-ollama PyPDF2 colorama faiss-cpu

 ## 🛠 Instalação do Ollama
 1. Baixe e instale o Ollama em https://ollama.com/download
 2. Verifique se está rodando:
   ```bash
   ollama run mistral

 ## 📂 Estrutura do projeto

  chatbot-pdf/
 │── inputs/        # Coloque aqui seus PDFs e TXTs
 │── main.py        # Código principal do chatbot
 │── README.md      # Documentação


 ## 💻 Exemplo de uso

 ✅ Chatbot iniciado! Digite sua pergunta ou 'sair' para encerrar.

 Pergunta: O que está escrito no arquivo exemplo?
 Resposta:
 - Documento de teste para verificar leitura de PDF
 - Tema principal: Inteligência Artificial
 - Objetivo: simular tarefas que exigem inteligência humana.
