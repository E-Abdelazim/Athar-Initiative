# Task: Call a Chat Completion API and analyze tokens and cost automatically.

import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. Load the settings from the .env file
load_dotenv()
api_key = os.getenv("API_KEY")
base_url = os.getenv("BASE_URL")
model = os.getenv("MODEL")
input_price = float(os.getenv("INPUT_PRICE_PER_1M"))    # USD per 1 million prompt tokens
output_price = float(os.getenv("OUTPUT_PRICE_PER_1M"))  # USD per 1 million completion tokens

# 2. Create the client (works with OpenAI or any OpenAI-compatible gateway)
client = OpenAI(api_key=api_key, base_url=base_url)

# 3. Send the messages to the model
question = "Explain what an API is in two sentences."
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful teaching assistant."},
        {"role": "user", "content": question},
    ],
)

# 4. Read the answer and the token counts from the response
answer = response.choices[0].message.content
prompt_tokens = response.usage.prompt_tokens
completion_tokens = response.usage.completion_tokens
total_tokens = response.usage.total_tokens

# 5. Calculate the estimated cost
input_cost = prompt_tokens / 1_000_000 * input_price
output_cost = completion_tokens / 1_000_000 * output_price
total_cost = input_cost + output_cost

# 6. Print a formatted report
print("===== Chat Completion =====")
print(f"Model    : {model}")
print(f"Question : {question}")
print(f"Answer   : {answer}")
print("===== Token & Cost Analysis =====")
print(f"Prompt tokens     : {prompt_tokens:>6}   cost: ${input_cost:.6f}")
print(f"Completion tokens : {completion_tokens:>6}   cost: ${output_cost:.6f}")
print(f"Total tokens      : {total_tokens:>6}   cost: ${total_cost:.6f}")
print("=================================")
