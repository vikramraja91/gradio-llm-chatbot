import os

from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define message list with proper type hint
messages: list[ChatCompletionMessageParam] = [
    {"role": "user", "content": "Tell me a joke"}
]

response = client.chat.completions.create(
    model="gpt-5-nano",
    messages=messages
)

print(response.choices[0].message.content)