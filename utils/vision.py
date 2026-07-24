from openai import OpenAI
from dotenv import load_dotenv
import os
import base64

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)


def encode_image(uploaded_file):
    uploaded_file.seek(0)
    return base64.b64encode(uploaded_file.read()).decode("utf-8")


def analyze_image(uploaded_file):

    image_base64 = encode_image(uploaded_file)

    try:

        completion = client.chat.completions.create(

                                model="nvidia/nemotron-nano-12b-v2-vl:free",

            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """
You are MedVitals AI.

Analyze this medical image.

Provide:

1. Observation
2. Possible Condition
3. Recommendation
4. Disclaimer

This is educational only.
"""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_base64}"
                            }
                        }
                    ]
                }
            ]

        )

        if (
            completion.choices
            and completion.choices[0].message
            and completion.choices[0].message.content
        ):
            return completion.choices[0].message.content

        return "❌ AI did not return any response."

    except Exception as e:
        return f"❌ Image Analysis Error:\n\n{e}"