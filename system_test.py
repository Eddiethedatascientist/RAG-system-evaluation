import os
import json
import statistics
current = os.getcwd()
json_path = os.path.join(current, "data", "raw_responses.json")
#Setting up the assessment criteria
def api_reliability(input_data):
    count_success = 0
    count_retrieve = 0
    count_chat = 0
    for item in input_data:
        if item["context_endpoint"]["status_code"] == 200:
            count_success += 1
            count_retrieve +=  1
        if item["chat_endpoint"]["status_code"] == 200:
            count_success += 1
            count_chat += 1
    percentage = round((count_success * 100) / (2 * len(input_data)), 2)
    retrieve = round((count_retrieve * 100) / (len(input_data)), 2)
    chat = round((count_chat * 100) / (len(input_data)), 2)
    return percentage, retrieve, chat

def api_success(input_data):
    count_success = 0
    for item in input_data:
        if item["context_endpoint"]["status_code"] == 200:
            count_success += 1
        if item["chat_endpoint"]["status_code"] == 200:
            count_success += 1
    return count_success


def response_speed(input_data):
    response_time = []
    for item in input_data:
        response_time.append(item["context_endpoint"]["latency_seconds"])
        response_time.append(item["chat_endpoint"]["latency_seconds"])
    mean = statistics.mean(response_time)
    median = statistics.median(response_time)
    fast = min(response_time)
    slow = max(response_time)
    return mean, median, fast, slow

def retrieval_cover(input_data):
    success_queries = api_success(input_data)
    count_retrieve = 0
    for item in input_data:
        if len(item["context_endpoint"]["response"]["contexts"]) > 0:
            count_retrieve += 1
        if len(item["chat_endpoint"]["response"]["contexts"]) > 0:
            count_retrieve += 1
    coverage = round(count_retrieve  * 100 / success_queries, 2)
    return coverage

def diversity(input_data):
    unique = set()
    for item in input_data:
        for x in item["context_endpoint"]["response"]["contexts"]:
            unique.add(x["source"])
    return unique

if __name__ == "__main__":
    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    print(data)
    reliable, r, c = api_reliability(data)
    success = api_success(data)
    mean, median, fast, slow = response_speed(data)
    coverage = retrieval_cover(data)
    diversity = diversity(data)
    print()
    print("\n===== SYSTEM TEST SUMMARY =====")

    print("\n--- API Reliability ---")
    print("Overall success rate:", reliable, "%")
    print("Context success rate:", r, "%")
    print("Chat success rate:", c, "%")

    print("\n--- Response Speed ---")
    print("Mean latency:", round(mean, 3), "seconds")
    print("Median latency:", round(median, 3), "seconds")
    print("Fastest response:", round(fast, 3), "seconds")
    print("Slowest response:", round(slow, 3), "seconds")

    print("\n--- Retrieval Coverage ---")
    print("Successful requests:", success)
    print("Retrieval coverage:", coverage, "%")
    

    