import requests
import os
import json
import time
from dotenv import load_dotenv
from test_set import testing_set

# 1. Load API key
load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY not found. Check your .env file.")

BASE_URL = "https://47renim63tivpbtha5er4p3hqi0yrtwi.lambda-url.eu-north-1.on.aws"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}
OUTPUT_FILE = "data/raw_responses.json"
os.makedirs("data", exist_ok=True)
def collect_response(question):
    result = {
        "id": question["id"],
        "question": question["question"],
        "question_type": question["question_type"],
        "answerable": question["answerable"]
    }
    try:
        start = time.perf_counter()

        response = requests.post(
            f"{BASE_URL}/v1/context",
            headers=headers,
            json={"query": question["question"]},
            timeout=60
        )

        context_latency = time.perf_counter() - start

        result["context_endpoint"] = {
            "status_code": response.status_code,
            "latency_seconds": context_latency,
            "response": response.json()
        }
    except (requests.RequestException, ValueError) as e:
        result["context_endpoint"] = {
            "error": str(e)
        }
    try:
        start = time.perf_counter()

        response = requests.post(
            f"{BASE_URL}/v1/chat/completions",
            headers=headers,
            json={
                "messages": [
                    {
                        "role": "user",
                        "content": question["question"]
                    }
                ]
            },
            timeout=60
        )
        chat_latency = time.perf_counter() - start
        result["chat_endpoint"] = {
            "status_code": response.status_code,
            "latency_seconds": chat_latency,
            "response": response.json()
        }

    except (requests.RequestException, ValueError) as e:
        result["chat_endpoint"] = {
            "error": str(e)
        }

    return result

all_responses = []

for question in testing_set:

    print(f"\nCollecting {question['id']}: {question['question']}")

    result = collect_response(question)
    all_responses.append(result)

    print(f"Finished {question['id']}")
    time.sleep(1)

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(all_responses, file, ensure_ascii=False, indent=4)
print(f"\nCollection completed! Results saved to {OUTPUT_FILE}")
