# Course FAQ Assistant: a basic RAG (Retrieval-Augmented Generation) app.
# It answers student questions using ONLY the course documents in the docs/ folder.

import os
import re
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

DOCS_FOLDER = Path(__file__).parent / "docs"
TOP_K = 3  # how many chunks we send to the model

STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "was", "be", "to", "of", "in", "on", "at",
    "for", "and", "or", "i", "my", "me", "we", "you", "your", "it", "do", "does",
    "can", "what", "when", "where", "who", "how", "which", "if", "with", "this",
    "that", "there", "any", "from", "by", "about", "will", "should", "please",
}


# ---------- Step 1: load the documents and split them into chunks ----------
def load_chunks():
    """Each paragraph (separated by a blank line) becomes one chunk."""
    chunks = []
    for file in sorted(DOCS_FOLDER.glob("*.txt")):
        text = file.read_text(encoding="utf-8")
        for paragraph in text.split("\n\n"):
            if paragraph.strip():
                chunks.append({"source": file.name, "text": paragraph.strip()})
    return chunks


# ---------- Step 2: retrieve the chunks that match the question ----------
def words(text):
    """Lowercase, keep only words, drop stop words, and drop a final 's' (exams -> exam)."""
    result = set()
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w not in STOP_WORDS:
            result.add(w[:-1] if len(w) > 3 and w.endswith("s") else w)
    return result


def retrieve(question, chunks, k=TOP_K):
    """Score = number of question words found in the chunk. Return the best k chunks."""
    q_words = words(question)
    scored = [(len(q_words & words(c["text"])), c) for c in chunks]
    scored = [item for item in scored if item[0] > 0]  # ignore chunks with no match
    scored.sort(key=lambda item: item[0], reverse=True)
    return [c for score, c in scored[:k]]


# ---------- Step 3: generate the answer with the LLM ----------
def build_prompt(question, found_chunks):
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in found_chunks)
    return (
        "Answer the student's question using ONLY the course information below.\n"
        "If the answer is not in the information, say: \"I don't know, please ask the "
        "teaching assistant.\" Keep the answer short and mention the source file.\n\n"
        f"COURSE INFORMATION:\n{context}\n\nQUESTION: {question}"
    )


def ask(question, chunks, client, model):
    found = retrieve(question, chunks)
    if not found:  # nothing relevant: don't call the model, don't guess
        return "I don't know, please ask the teaching assistant.", []
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful teaching assistant for CS101."},
            {"role": "user", "content": build_prompt(question, found)},
        ],
        temperature=0,
    )
    return response.choices[0].message.content, found


def make_client():
    load_dotenv()
    client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))
    return client, os.getenv("MODEL")


# ---------- Step 4: chat loop ----------
def main():
    client, model = make_client()
    chunks = load_chunks()
    print(f"Course FAQ Assistant ({model}). Loaded {len(chunks)} chunks.")
    print("Type your question, or 'exit' to quit.\n")
    while True:
        question = input("You: ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue
        answer, found = ask(question, chunks, client, model)
        print(f"\nAssistant: {answer}")
        print("Sources:", ", ".join(sorted({c["source"] for c in found})) or "none")
        print()


if __name__ == "__main__":
    main()
