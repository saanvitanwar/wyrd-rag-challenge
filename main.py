import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. LOAD: Read the manual 'wiki.txt'
print("--- 1. Loading wiki.txt ---")
loader = TextLoader("wiki.txt")
docs = loader.load()

# 2. CHUNK: Small chunks
print("--- 2. Chunking text ---")
text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
chunks = text_splitter.split_documents(docs)

# 3. EMBED & STORE: Create the local database
print("--- 3. Creating Local Vector Database ---")
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector_db = Chroma.from_documents(
    documents=chunks, 
    embedding=embeddings, 
    persist_directory="./chroma_db"
)

# 4. BRAIN: Initialize Llama 3
llm = ChatOllama(model="llama3", temperature=0)

# 5. PROMPT: Give the AI the Wyrd persona
template = """
You are a witty, grounded, and helpful AI assistant for Wyrd Media Labs. 
Use the following context to answer the question. 

Context:
{context}

Question: {question}

Answer:
"""
prompt = ChatPromptTemplate.from_template(template)

# 6. THE CHAIN
rag_chain = (
    {"context": vector_db.as_retriever(search_kwargs={"k": 5}), "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 7. TEST: Ask the specific questions from the trial
# 7. INTERACTIVE CHAT: Ask questions via the terminal
print("\n--- 4. Live Wiki Chat (Type 'exit' to quit) ---")

while True:
    user_query = input("\nASK A QUESTION: ")
    
    if user_query.lower() in ['exit', 'quit', 'bye']:
        print("Goodbye! Stay Wyrd. ✌️")
        break
        
    if not user_query.strip():
        continue

    print("Thinking...")
    response = rag_chain.invoke(user_query)
    
    print("-" * 30)
    print(f"ANSWER: {response}")
    print("-" * 30)