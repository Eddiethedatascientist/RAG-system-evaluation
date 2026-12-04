
import os
import json
import csv
import asyncio
import traceback
from pathlib import Path

from dotenv import load_dotenv
from openai import AsyncOpenAI

from ragas.llms import llm_factory
from ragas.embeddings import embedding_factory

from ragas.metrics.collections import (
    ContextPrecisionWithReference,
    ContextRecall,
    Faithfulness,
    AnswerRelevancy
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("LEHMUS_API_KEY")

if not API_KEY:
    raise ValueError("LEHMUS_API_KEY is missing from .env")

BASE_URL = "https://api.lehmus-ai.oulu.fi/v1"

LLM_MODEL = "wnofibsjlomanbprgbdp"
EMBEDDING_MODEL = "sxnzyzvwqxurdogkfxoe"

RAW_FILE = DATA_DIR / "raw_responses.json"
RESULT_FILE = DATA_DIR / "ragas_results.csv"
SUMMARY_FILE = DATA_DIR / "ragas_summary.json"
ERROR_FILE = DATA_DIR / "ragas_errors.txt"

print("===== INITIALIZING LEHMUS =====")

llm_client = AsyncOpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

embedding_client = AsyncOpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

judge_llm = llm_factory(
    model=LLM_MODEL,
    provider="openai",
    client=llm_client
)

judge_embeddings = embedding_factory(
    model=EMBEDDING_MODEL,
    provider="openai",
    client=embedding_client
)

print("LLM initialized.")
print("Embeddings initialized.")


metrics = {
    "context_precision": ContextPrecisionWithReference(
        llm=judge_llm
    ),

    "context_recall": ContextRecall(
        llm=judge_llm
    ),

    "faithfulness": Faithfulness(
        llm=judge_llm
    ),

    "answer_relevancy": AnswerRelevancy(
        llm=judge_llm,
        embeddings=judge_embeddings
    )
}


def load_test_data():

    from test_set import testing_set

    with open(RAW_FILE, "r", encoding="utf-8") as file:
        raw_data = json.load(file)

    references = {
        item["id"]: item
        for item in testing_set
        if item["answerable"] is True
    }

    rows = []

    for item in raw_data:

        question_id = item["id"]

        if question_id not in references:
            continue

        context_data = item["context_endpoint"]
        chat_data = item["chat_endpoint"]

        if context_data["status_code"] != 200:
            print("Skipping", question_id, "- context request failed")
            continue

        if chat_data["status_code"] != 200:
            print("Skipping", question_id, "- chat request failed")
            continue

        contexts = context_data["response"].get("contexts", [])

        retrieved_contexts = [
            chunk["text"]
            for chunk in contexts
            if isinstance(chunk, dict) and chunk.get("text")
        ]

        answer = (
            chat_data["response"]["choices"][0]["message"]["content"]
        )

        reference = references[question_id]["r_answer"]

        if not retrieved_contexts or not answer or not reference:
            print("Skipping", question_id, "- incomplete data")
            continue

        rows.append({
            "id": question_id,
            "user_input": item["question"],
            "retrieved_contexts": retrieved_contexts,
            "response": answer,
            "reference": reference
        })

    return rows


async def evaluate_question(row):

    result = {
        "id": row["id"],
        "question": row["user_input"]
    }

    print("\nQuestion:", row["id"])

    for metric_name, metric in metrics.items():

        print("\nRunning:", metric_name)

        try:
            if metric_name == "context_precision":
                score = await metric.ascore(
                    user_input=row["user_input"],
                    reference=row["reference"],
                    retrieved_contexts=row["retrieved_contexts"]
                )

            elif metric_name == "context_recall":
                score = await metric.ascore(
                    user_input=row["user_input"],
                    reference=row["reference"],
                    retrieved_contexts=row["retrieved_contexts"]
                )

            elif metric_name == "faithfulness":
                score = await metric.ascore(
                    user_input=row["user_input"],
                    response=row["response"],
                    retrieved_contexts=row["retrieved_contexts"]
                )

            elif metric_name == "answer_relevancy":
                score = await metric.ascore(
                    user_input=row["user_input"],
                    response=row["response"]
                )

            result[metric_name] = float(score)

            print("Score:", round(float(score), 4))

        except Exception:
            result[metric_name] = None

            error_message = traceback.format_exc()

            print("METRIC FAILED:")
            print(error_message)

            with open(ERROR_FILE, "a", encoding="utf-8") as file:
                file.write(
                    f"\n\n===== {row['id']} | {metric_name} =====\n"
                )
                file.write(error_message)

    return result


def save_results(results):

    fields = [
        "id",
        "question",
        "context_precision",
        "context_recall",
        "faithfulness",
        "answer_relevancy"
    ]

    with open(
        RESULT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(results)




async def main():

    print("\n===== RAGAS EVALUATION =====")

    rows = load_test_data()

    print("Questions loaded:", len(rows))

    if not rows:
        raise ValueError("No answerable questions found.")
    rows_to_evaluate = rows

    print("Questions to evaluate:", len(rows_to_evaluate))

    if ERROR_FILE.exists():
        ERROR_FILE.unlink()

    results = []

    for index, row in enumerate(rows_to_evaluate, start=1):

        print(
            f"\n===== QUESTION {index}/{len(rows_to_evaluate)} ====="
        )

        result = await evaluate_question(row)

        results.append(result)

        save_results(results)

    metric_names = [
        "context_precision",
        "context_recall",
        "faithfulness",
        "answer_relevancy"
    ]

    summary = {
        "total_questions": len(results),
        "metrics": {}
    }

    for name in metric_names:

        valid_scores = [
            row[name]
            for row in results
            if row.get(name) is not None
        ]

        summary["metrics"][name] = {
            "mean": (
                sum(valid_scores) / len(valid_scores)
                if valid_scores else None
            ),
            "evaluated_questions": len(valid_scores)
        }

    with open(
        SUMMARY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(summary, file, indent=4)

    print("\n===== SUMMARY =====")

    print(json.dumps(summary, indent=4))

    print("\nSaved:", RESULT_FILE)
    print("Saved:", SUMMARY_FILE)

    if ERROR_FILE.exists():
        print("Errors recorded in:", ERROR_FILE)


if __name__ == "__main__":
    asyncio.run(main())
