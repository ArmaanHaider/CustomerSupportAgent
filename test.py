from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() #loads variables from .env
client = OpenAI() #automatically reads openai key from environment

response = client.responses.create(
    model="gpt-6-luna",
    input="What are the three primary colors?",
)

print(response.output_text)