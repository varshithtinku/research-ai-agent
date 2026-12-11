from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

print("="*40)
print(" My Assistant")
print("="*40)

messages = []

while True:
    user_intput = input("\nYou: ")
    messages.append(
        {
            "role" : "User",
            "content" : user_intput
        }
    )
    if user_intput.lower() == "quit":
        print("\nAI: Good Bye! Have a great day")
        break
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )
    ai_reply = response.choices[0].message.content
    print("\nAI: ",ai_reply)
    messages.append(
        {
            "role" : "assistant",
            "content" : ai_reply
        }
    )
