import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["XAI_API_KEY"],
    base_url="https://api.x.ai/v1"
)

models = client.models.list()

print("Grok API connected successfully!")
print("\nAvailable models:\n")

for model in models.data:
    print(model.id)