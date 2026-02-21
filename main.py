import os
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama
from langchain_community.embeddings import OllamaEmbeddings
from colorama import Fore, Style

try:
    from langchain.chains.retrieval_qa import RetrievalQA
    _HAS_RETRIEVAL_QA = True
except Exception:
    RetrievalQA = None
    _HAS_RETRIEVAL_QA = False

# 1. Ler PDFs e .txt da pasta inputs
pdf_folder = "inputs"
texts = []

for file in os.listdir(pdf_folder):
    path = os.path.join(pdf_folder, file)
    if file.lower().endswith(".pdf"):
        try:
            reader = PdfReader(path)
            file_text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    file_text += page_text + "\n"
            if file_text:
                texts.append(file_text)
        except Exception as e:
            print(f"Erro ao ler PDF '{file}': {e}")
    elif file.lower().endswith(".txt"):
        try:
            with open(path, "r", encoding="utf-8") as f:
                texts.append(f.read())
        except Exception as e:
            print(f"Erro ao ler TXT '{file}': {e}")

if not texts:
    print("Nenhum arquivo legível encontrado na pasta 'inputs'. Saindo.")
    raise SystemExit(1)

text = "\n".join(texts)

# 📄 Mostrar resumo inicial dos documentos
llm = Ollama(model="mistral")  # ou "llama2"
print(Fore.YELLOW + "📄 Resumo inicial dos documentos:" + Style.RESET_ALL)
try:
    resumo_inicial = llm.invoke("Resuma em português, de forma clara e objetiva, o seguinte texto:\n\n" + text)
    print(resumo_inicial)
except Exception as e:
    print(Fore.RED + f"Erro ao gerar resumo inicial: {e}" + Style.RESET_ALL)

# 2. Dividir texto em pedaços
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = splitter.split_text(text)

# 3. Criar embeddings e banco vetorial
embeddings = OllamaEmbeddings(model="mistral")  # ou "llama2"
db = FAISS.from_texts(chunks, embeddings)

# 4. Criar chatbot
if _HAS_RETRIEVAL_QA:
    qa = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=db.as_retriever())
    def run_query(q):
        return qa.run(q)
else:
    print("Aviso: 'RetrievalQA' não disponível — usando fallback simples.")
    retriever = db.as_retriever()
    def run_query(q):
        docs = retriever.invoke(q)
        if not isinstance(docs, list):
            docs = [docs]

        context = "\n\n".join([getattr(d, 'page_content', str(d)) for d in docs[:4]])
        prompt = (
            "Responda em Português de forma clara e organizada. "
            "Use tópicos ou bullet points sempre que possível. "
            "Se for um resumo, destaque os pontos principais. "
            f"Contexto:\n{context}\n\nPergunta: {q}\nResposta:"
        )
        try:
            return llm.invoke(prompt)  # ✅ único método suportado
        except Exception as e:
            return f"Erro ao chamar LLM: {e}"

# 🚨 Loop final corrigido: usa SEMPRE run_query()
print(Fore.GREEN + "✅ Chatbot iniciado! Digite sua pergunta ou 'sair' para encerrar." + Style.RESET_ALL)

while True:
    query = input(Fore.CYAN + "\nPergunta: " + Style.RESET_ALL)
    if query.lower() in ["sair", "exit", "quit"]:
        print(Fore.YELLOW + "👋 Até logo, Arthur!" + Style.RESET_ALL)
        break
    resposta = run_query(query)
    print(Fore.MAGENTA + "Resposta:" + Style.RESET_ALL, resposta)