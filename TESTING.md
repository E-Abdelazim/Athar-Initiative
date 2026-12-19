# Testing and validation

Run `python test_queries.py`. It asks 6 questions and saves the real answers in
`test_results.md`. Copy the answers from that file into the "Answer" column below.

## 1. Sample queries

| # | Question | Type | Chunks retrieved (checked) | Expected answer | Answer (paste from test_results.md) |
|---|---|---|---|---|---|
| 1 | What happens if I submit my assignment late? | Normal | 02_assignments_policy (deadline + late rule) | Lose 10% per late day; after 3 days it gets zero | |
| 2 | When is the midterm exam and what does it cover? | Normal | 03_exams (midterm) | Week 7, lectures 1 to 6, 60 minutes, Hall 3 | |
| 3 | How is the final grade calculated? | Normal | 01_course_info (grading) | Quizzes 10%, assignments 20%, midterm 20%, labs 10%, final 40%; pass = 50% | |
| 4 | I was sick and missed the midterm. What should I do? | Needs the right paragraph | 03_exams (make-up) | Make-up exam; request to student affairs within one week, with medical excuse | |
| 5 | What is the date of the final exam? | Answer NOT in docs | 03_exams (final exam) | Docs only say the faculty publishes the timetable, so no date. Should not invent one | |
| 6 | What is the capital of France? | Off-topic | none | "I don't know, please ask the teaching assistant." (no LLM call) | |

## 2. Observations

- Questions 1 to 3: the right paragraph is ranked first, so the model has what it needs.
- Question 4: the make-up paragraph is found, but only because of the word "midterm".
  The word "sick" does not match "illness" or "medical", because retrieval is keyword based.
- Question 5: a good test of hallucination. The model should say the timetable comes from
  the faculty and not invent a date.
- Question 6: no keyword matches, so the app answers "I don't know" without calling the LLM
  (saves cost and avoids off-topic answers).
- Every answer shows its source file, so a student or TA can check it.

## 3. Limitations

1. **Keyword retrieval**: synonyms are missed ("sick" vs "illness", "deadline" vs "due date").
   Fix: use embeddings (vector search) instead of word counting.
2. **Common words can pull in extra chunks** (e.g. "final" brings both the grading and
   final-exam paragraphs). It is harmless here but adds tokens.
3. **Small, made-up document set** (4 files). Real course files (PDF, Word) would need a
   text extractor and better chunking.
4. **English only**: Arabic questions will not match the English documents.
5. **No memory**: each question is answered alone; follow-up questions like "and the final?" lose context.
6. **LLM can still make mistakes**: the prompt limits it to the documents, but answers should be checked for important matters (grades, excuses).
