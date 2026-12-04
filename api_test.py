import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://47renim63tivpbtha5er4p3hqi0yrtwi.lambda-url.eu-north-1.on.aws"
def context_inspect(data):
    """
    Print the inspected context of each data end point retrieval
    """
    print("Numbers of retrieved chunk: ", len(data))
    for i, item in enumerate(data, start=1):
        print(f"\n--- Chunk {i} ---")
        print("Score: ", item["score"])
        print("Source: ", item["source"])
        print("Page: ", item["page"])
        print("Text: ", item["text"])
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Our test question
query = "What is Retrieval-Augmented Generation (RAG)?"

# 1. Retrieval only
context_response = requests.post(
    f"{BASE_URL}/v1/context",
    headers=headers,
    json={
        "query": query
    }
)

print("=== RETRIEVAL RESPONSE ===")
print("Status:", context_response.status_code)
print(context_response.json())


# 2. Retrieval + Generation
chat_response = requests.post(
    f"{BASE_URL}/v1/chat/completions",
    headers=headers,
    json={
        "messages": [
            {
                "role": "user",
                "content": query
            }
        ]
    }
)

print("\n=== CHAT RESPONSE ===")
print("Status:", chat_response.status_code)
print(chat_response.json())
print()
print()
context_data = context_response.json()
chat_data = chat_response.json()

print("\n======= Context retrieval only =======")

print("Query:", context_data["query"])
context_inspect(context_data["contexts"])


print("\n======= Generated answer =======")

answer = chat_data["choices"][0]["message"]["content"]
print(answer)
print("\n======= Chat retrieved contexts =======")
context_inspect(chat_data["contexts"])
print("\n======= Token usage =======")
print(chat_data["usage"])
