import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
ENDPOINT = os.environ["AZURE_OPENAI_ENDPOINT"]
API_KEY = os.environ["AZURE_OPENAI_KEY"]
DEPLOYMENT = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = OpenAI(
    base_url=ENDPOINT,
    api_key=API_KEY,
)

messages = [
    {"role": "system", "content": "You are a friendly, concise assistant."},
]

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Goodbye!")
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=DEPLOYMENT,
            messages=messages,
        )
        reply = response.choices[0].message.content
        print("Bot:", reply)
        messages.append({"role": "assistant", "content": reply})
    except Exception as error:
        print("Something went wrong:", error)
        messages.pop()