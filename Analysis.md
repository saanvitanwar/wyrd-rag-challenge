# Wyrd Media Labs -Ai Engineer - R1: Trial By Fire
**Prepared by:** SAANVI TANWAR

## 1. Project Overview
I have developed a Local-First Retrieval-Augmented Generation system designed to transform the Wyrd Company Wiki into an intelligent, interactive assistant. The system is capable of answering complex questions about the company's history, mission, and brand guidelines with a witty and grounded persona.

## 2. Technical Architecture
The system is built using a modern AI stack that prioritizes privacy, cost-efficiency, and local execution:

## 1.The Imports (The Tools)

--> os: Helps Python talk to your Mac's folders.

--> TextLoader: The "eye" that reads your wiki.txt file.

--> RecursiveCharacterTextSplitter: The "scissors" that cut long text into small snippets.

--> Chroma: local "filing cabinet" where snippets are stored.

--> OllamaEmbeddings & ChatOllama: The "Brain" (Llama 3) and the "Translator" (Embeddings).

--> ChatPromptTemplate: The "Script" that tells the AI how to behave (its persona).

--> RunnablePassthrough & StrOutputParser: The "Pipes" that move data through the system.



## 2. Loading & Chunking

loader = TextLoader("wiki.txt")
docs = loader.load()

--> Opens wiki.txt and pulls all the text into memory.


text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
chunks = text_splitter.split_documents(docs)

--> LLMs have a limit on how much they can "read" at once. We chop the text into 600-character chunks.

--> The Overlap: The 100 characters of overlap ensure that if a sentence is cut in half, the meaning is preserved in both chunks.



## 3. The Vector Database 


embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector_db = Chroma.from_documents(documents=chunks, embedding=embeddings, persist_directory="./chroma_db")

--> Computers don't understand words; they understand math. nomic-embed-text converts your text chunks into Vectors (long lists of numbers).

-->  These numbers are saved in the chroma_db folder. This allows the AI to "search" for meaning rather than just keywords.



## 4. The Brain & Persona 


llm = ChatOllama(model="llama3", temperature=0)

-->  This makes the AI "focused."


template = """You are a witty, grounded assistant... Context: {context} Question: {question} Answer:"""
prompt = ChatPromptTemplate.from_template(template)

-->  This is the most important part of the brand. It tells the AI: "Don't just answer; answer like a member of Wyrd Media Labs."

## 5. The Chain (The Workflow )

rag_chain = (
    {"context": vector_db.as_retriever(search_kwargs={"k": 5}), "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

--> This is a LangChain Expression Language (LCEL) pipe. Here is the flow:

-->  Takes the user's question, looks in the "filing cabinet" (ChromaDB), and finds the 5 most relevant chunks of text.

--> Prompt: Plugs those chunks into the {context} slot and the question into the {question} slot.

--> LLM: Sends that full story to Llama 3.

--> Parser: Cleans up the AI's response so it’s just plain text.

## 6. The User Loop

while True:
    user_query = input("\nASK A QUESTION: ")
    ...
    response = rag_chain.invoke(user_query)

-->  This keeps the script running so you can have a back-and-forth conversation.

--> invoke: This triggers the entire "Chain" we built


## breakdown of solve_inbox.py:

## 1. The Brain Transplant

from main import rag_chain 

-->   This is a very "pro" move. Instead of rewriting all the AI code, we are simply importing the rag_chain we already built in main.py.

-->  : It ensures that the "Brain" answering the inbox is the exact same one that knows the Wiki and has the "Wyrd" persona.


## 2. Reading the Pile

with open("inbox.txt", "r") as f:
    questions = f.readlines()

-->   It opens your inbox.txt file and reads every line.

-->  It creates a list of strings called questions. If you have 5 questions in that file, the list will have 5 items.


## 3. The "Assembly Line" Loop

with open("replies.txt", "w") as out:
    for q in questions:

-->   It creates a new file called replies.txt. The "w" stands for Write mode.

-->   The for q in questions: tells Python: "Take one question at a time and do the following steps until we reach the end of the list."

## 4. Thinking and Writing

answer = rag_chain.invoke(q.strip())

-->  It sends the question (q) to your AI. .strip() is used to clean up any extra invisible spaces or "new line" characters at the end of the text.

-->   This triggers the entire RAG process: searching the Wiki, finding the context, and generating the witty answer.


out.write(f"QUESTION: {q}\nREPLY: {answer}\n")
out.write("-" * 50 + "\n")

-->   It writes the question and the AI's answer into the replies.txt file, separated by a dashed line (-----) so it's easy for a human to read later.

## 
5. The Finished Alert

print("--- DONE! All replies saved to replies.txt ---")

-->  It gives you a confirmation in the terminal so you know the AI has finished its "shift" and the file is ready.


