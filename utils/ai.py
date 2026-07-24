import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("❌ OPENROUTER_API_KEY not found in .env file.")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
)

# Free models (fallback list)
MODELS = [
    "qwen/qwen3-30b-a3b",
]


def analyze_text(symptoms):
    prompt = f"""
You are MedVitals AI.

You are an experienced AI Medical Assistant.

The user symptoms are:

{symptoms}

Respond in this format:

## Possible Condition

## Severity

## Home Care

## Medicines (General OTC suggestions only if appropriate)

## Should Visit Doctor?

## Disclaimer

Important:
- Do not claim certainty.
- Recommend seeing a doctor if symptoms are severe.
- This is educational information only.
"""

    last_error = None

    for model in MODELS:
        try:
            completion = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful AI Medical Assistant.",
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                temperature=0.3,
            )

            return completion.choices[0].message.content

        except Exception as e:
            print(f"Model {model} failed: {e}")
            last_error = e

    return (
        "❌ All free AI models are currently busy or unavailable.\n\n"
        "Please wait a few minutes and try again.\n\n"
        f"Last error:\n{last_error}"
    )