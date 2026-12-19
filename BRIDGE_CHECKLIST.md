# Bridge checklist

> If the course gave you an official checklist, use its items and copy the evidence from here.

| # | Concept | Done | Where it is shown |
|---|---|---|---|
| 1 | Set up a Python virtual environment and install packages from `requirements.txt` | ✅ | README section 6 |
| 2 | Keep API keys out of code using `.env`, `.env.example` and `.gitignore` | ✅ | `.env.example`, `.gitignore` |
| 3 | Call an LLM with the Chat Completion API (system + user messages) | ✅ | `ask()` in `rag_app.py` |
| 4 | Use an OpenAI-compatible gateway by changing `BASE_URL` and `MODEL` | ✅ | `make_client()` |
| 5 | Write a clear prompt with rules (use only the context, say "I don't know") | ✅ | `build_prompt()` |
| 6 | Control output with parameters (`temperature=0`) | ✅ | `ask()` |
| 7 | Understand tokens and cost (only 3 chunks sent; no LLM call when nothing matches) | ✅ | `TOP_K`, `ask()` |
| 8 | Explain RAG: Retrieve, Augment, Generate | ✅ | README section 3 |
| 9 | Load documents and split them into chunks | ✅ | `load_chunks()` |
| 10 | Retrieve relevant chunks for a question | ✅ | `retrieve()` |
| 11 | Reduce hallucination by grounding answers and citing sources | ✅ | Prompt + "Sources:" line |
| 12 | Test with normal, missing-answer and off-topic questions | ✅ | `test_queries.py`, `TESTING.md` |
| 13 | Identify limitations and possible improvements | ✅ | TESTING.md section 3 |
| 14 | Document the app (purpose, LLM, architecture, technologies) | ✅ | `README.md` |
