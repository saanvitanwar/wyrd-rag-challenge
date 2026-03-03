from main import rag_chain # This imports your working AI from the other file

# 1. Read the questions
with open("inbox.txt", "r") as f:
    questions = f.readlines()

print(f"--- Processing {len(questions)} Support Emails ---")

# 2. Answer them and save to a file
with open("replies.txt", "w") as out:
    for q in questions:
        print(f"Answering: {q.strip()}")
        answer = rag_chain.invoke(q.strip())
        out.write(f"QUESTION: {q}\nREPLY: {answer}\n")
        out.write("-" * 50 + "\n")

print("--- DONE! All replies saved to replies.txt ---")