# Runs sample questions through the assistant and saves the results to test_results.md
from rag_app import load_chunks, ask, make_client

QUESTIONS = [
    "What happens if I submit my assignment late?",       # normal question
    "When is the midterm exam and what does it cover?",   # normal question
    "How is the final grade calculated?",                 # normal question
    "I was sick and missed the midterm. What should I do?",  # needs info from one doc
    "What is the date of the final exam?",               # info NOT in the docs
    "What is the capital of France?",                     # off-topic question
]

client, model = make_client()
chunks = load_chunks()
lines = [f"# Test results\n\nModel: `{model}`\n"]
for i, q in enumerate(QUESTIONS, 1):
    answer, found = ask(q, chunks, client, model)
    sources = ", ".join(sorted({c["source"] for c in found})) or "none"
    print(f"{i}. {q}\n   -> {answer}\n   Sources: {sources}\n")
    lines.append(f"## {i}. {q}\n\n**Retrieved:** {sources}\n\n**Answer:** {answer}\n")

with open("test_results.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Saved to test_results.md")
