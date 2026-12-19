# Course FAQ Assistant (Week 5 Lab)

A small **document-based AI assistant (basic RAG)**. Students ask questions about a
course (deadlines, exams, grading, office hours) and the assistant answers using
**only** the course documents in `docs/`, and says which file the answer came from.

## 1. Purpose

Teaching assistants answer the same student questions many times
("What if I submit late?", "When is the midterm?"). This assistant answers them
from the official course documents, so students get a quick answer and staff save time.
If the answer is not in the documents, it says "I don't know, please ask the teaching assistant"
instead of guessing.

## 2. Selected LLM

Any chat model reached through an **OpenAI-compatible API** (ITI Gateway or OpenAI).
The model name is set in `.env` (`MODEL=`), for example `gpt-4o-mini`.
`temperature=0` is used so answers are stable and stick to the documents.

## 3. Architecture

```
 docs/*.txt ──► 1. Load & split into paragraphs (chunks)
                         │
 Question ─────► 2. Retrieve: score each chunk by shared keywords, keep top 3
                         │            (no match? answer "I don't know", no LLM call)
                         ▼
                 3. Build prompt = rules + top 3 chunks + question
                         │
                         ▼
                 4. LLM (chat completion) ──► Answer + source file names
```

## 4. Technologies

- Python 3.10+
- `openai` library (works with any OpenAI-compatible gateway)
- `python-dotenv` to read the key from `.env`
- No database and no embeddings: retrieval is simple keyword matching in plain Python

## 5. Implementation approach

| Step | Function in `rag_app.py` | What it does |
|---|---|---|
| Load | `load_chunks()` | Reads every `.txt` in `docs/`, splits on blank lines, keeps the file name as the source |
| Retrieve | `words()`, `retrieve()` | Turns text into a set of keywords (lowercase, no stop words), counts shared words, returns the top 3 chunks |
| Augment | `build_prompt()` | Puts the rules, the chunks and the question into one prompt |
| Generate | `ask()` | Sends the prompt to the LLM and returns the answer and the chunks used |
| Interface | `main()` | A simple chat loop in the terminal; type `exit` to quit |

## 6. Setup and run (Windows)

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```
Open `.env` and put your `API_KEY`, `BASE_URL` and `MODEL`. Then:

```
python rag_app.py        # chat with the assistant
python test_queries.py   # run the 6 test questions, saves test_results.md
```

## 7. Files

| File | Purpose |
|---|---|
| `rag_app.py` | The application |
| `test_queries.py` | Runs sample questions and saves `test_results.md` |
| `docs/` | The 4 course documents (made-up course CS101) |
| `TESTING.md` | Sample queries, responses, observations and limitations |
| `BRIDGE_CHECKLIST.md` | The completed bridge checklist |
| `.env.example` | Template for settings (the real `.env` is never uploaded) |
| `requirements.txt`, `.gitignore` | Dependencies, and files Git must ignore |

## 8. Limitations

See `TESTING.md` section 3.
