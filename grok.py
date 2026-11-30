import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = "grok-4.7"

client = OpenAI(
    api_key=os.environ["XAI_API_KEY"],
    base_url="https://api.x.ai/v1"
)


def generate(prompt, system_prompt="You are a multilingual AI assistant."):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    result = generate(
        "Explain the challenges of training AI models "
        "for low-resource and underrepresented languages."
    )

    print(result)