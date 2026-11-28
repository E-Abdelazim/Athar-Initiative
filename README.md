# Chat Completion API with Automated Token & Cost Analysis

A short Python script that sends a question to a Chat Completion API
(OpenAI or any OpenAI-compatible gateway, such as ITI Gateway), prints the
answer, then prints how many tokens were used and the estimated cost.

## Setup (Windows)

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and fill in:

| Setting | What to put |
|---|---|
| `API_KEY` | Your key from ITI Gateway (or OpenAI) |
| `BASE_URL` | The gateway's base URL (OpenAI: `https://api.openai.com/v1`) |
| `MODEL` | The model name exactly as the gateway lists it |
| `INPUT_PRICE_PER_1M` | Price in USD per 1 million prompt tokens |
| `OUTPUT_PRICE_PER_1M` | Price in USD per 1 million completion tokens |

## Run

```
python chat_cost.py
```

## Example output

```
===== Chat Completion =====
Model    : gpt-4o-mini
Question : Explain what an API is in two sentences.
Answer   : An API is ...
===== Token & Cost Analysis =====
Prompt tokens     :     27   cost: $0.000004
Completion tokens :     48   cost: $0.000029
Total tokens      :     75   cost: $0.000033
=================================
```

## How the cost is calculated

```
cost = prompt_tokens / 1,000,000 x input price
     + completion_tokens / 1,000,000 x output price
```

## Files

- `chat_cost.py`: the program
- `requirements.txt`: dependencies (openai, python-dotenv)
- `.env.example`: template for `.env`
- `.env`: your real key (private, never upload it)
- `.gitignore`: keeps `.env` and `venv/` out of Git
