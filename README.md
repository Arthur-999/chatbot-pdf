# 📄 Chatbot PDF/TXT com LangChain + Ollama

Este projeto é um chatbot capaz de **ler arquivos PDF e TXT**, gerar embeddings e responder perguntas sobre o conteúdo dos documentos.

O projeto utiliza **Python, LangChain, FAISS e Ollama**, permitindo consultar documentos através de perguntas em linguagem natural.

## 🚀 Funcionalidades

* 📄 Leitura automática de arquivos `.pdf` e `.txt` da pasta `inputs`
* 🧠 Geração de embeddings dos documentos
* 🔎 Busca de informações relevantes nos documentos
* 🤖 Respostas utilizando modelo de IA local através do Ollama
* 📝 Geração de resumo inicial dos documentos carregados
* 🇧🇷 Respostas em Português
* 📌 Respostas organizadas em tópicos
* 🎨 Interface colorida no terminal com `colorama`

## 🛠️ Tecnologias utilizadas

* Python 3.10+
* LangChain
* LangChain Community
* LangChain Ollama
* FAISS
* Ollama
* PyPDF2
* Colorama

## 📦 Instalação

Clone o repositório:

```bash
git clone https://github.com/Arthur-999/chatbot-pdf.git
cd chatbot-pdf
```

Crie e ative um ambiente virtual:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## 🦙 Configuração do Ollama

É necessário ter o Ollama instalado para executar o modelo de IA localmente.

Depois de instalar, execute o modelo:

```bash
ollama run mistral
```

O Ollama deve estar em execução antes de iniciar o chatbot.

## 📂 Estrutura do projeto

```text
chatbot-pdf/
│
├── inputs/              # Arquivos PDF e TXT utilizados pelo chatbot
├── scripts/             # Scripts auxiliares
├── main.py              # Código principal
├── requirements.txt     # Dependências do projeto
├── .gitignore           # Arquivos ignorados pelo Git
└── README.md            # Documentação
```

> O ambiente virtual `venv` não é enviado para o GitHub. As dependências podem ser instaladas através do arquivo `requirements.txt`.

## ▶️ Como executar

Com o ambiente virtual ativado:

```bash
python main.py
```

O chatbot será iniciado no terminal:

```text
📄 Resumo inicial dos documentos:

...

✅ Chatbot iniciado! Digite sua pergunta ou 'sair' para encerrar.

Pergunta:
```

## 💬 Exemplo de uso

```text
Pergunta: resume pra mim o pdf inteligencia artificial

Resposta:
Este documento apresenta informações relacionadas à Inteligência Artificial,
explicando seu conceito e sua aplicação na área da computação.
```

Também é possível fazer perguntas sobre o conteúdo dos documentos:

```text
Pergunta: posso enviar um texto para voce resumir?

Resposta:
Sim, posso ler e resumir um texto.
```

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido como prática de **Python, Inteligência Artificial, LangChain, processamento de documentos e integração com modelos de linguagem**.

Também faz parte do meu processo de aprendizado e desenvolvimento de projetos para portfólio na área de Tecnologia da Informação.

## 👨‍💻 Autor

**Arthur Barbosa**

GitHub:
https://github.com/Arthur-999
