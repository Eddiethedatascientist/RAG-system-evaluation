# RAG-system-evaluation
# LiteratureExplorer RAG System Evaluation

## 1. Project Overview

This project evaluates the LiteratureExplorer Retrieval-Augmented Generation (RAG) system developed by XYZ Inc. The evaluation combines Ragas-based assessment of answer quality with independent testing of the system's two API endpoints.

The evaluation focuses on four RAG quality metrics:
- Context Precision
- Context Recall
- Faithfulness
- Answer Relevancy

It also examines API reliability, response latency, retrieval coverage and the handling of unanswerable questions.

## 2. Project Structure

| File | Description |
|---|---|
| `api_test.py` | Performs an initial test of both API endpoints. |
| `test_set.py` | Contains the 20 evaluation questions, reference answers and source information. |
| `responses.py` | Sends the test questions to both endpoints and collects raw responses. |
| `system_test.py` | Evaluates API reliability, response time and retrieval coverage. |
| `ragas_evaluation.py` | Runs the four Ragas metrics on answerable questions. |
| `data/raw_responses.json` | Stores the raw API responses. |
| `data/ragas_results.csv` | Stores individual Ragas evaluation scores. |
| `data/ragas_summary.json` | Stores the mean scores and evaluation summary. |
| `ragas_errors.txt` | Records errors encountered during Ragas evaluation. |

## 3. Requirements

- Python 3.13
- LiteratureExplorer API key
- Lehmus AI API key (available through the University of Oulu network or VPN)

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## 4. Configuration

Create a `.env` file in the project root directory and add the following environment variables:

```env
API_KEY=your_literatureexplorer_api_key
LEHMUS_API_KEY=your_lehmus_api_key
```

Do not upload the `.env` file or expose API keys publicly.

## 5. Running the Evaluation

First, activate the virtual environment and install the dependencies.

Run the scripts in the following order:

**1. Test the API endpoints**

```bash
python api_test.py
```

**2. Collect responses for the test set**

```bash
python responses.py
```

This collects responses from both endpoints and saves them in `data/raw_responses.json`.

**3. Run the system evaluation**

```bash
python system_test.py
```

This calculates API success rates, response latency and retrieval coverage.

**4. Run the Ragas evaluation**

```bash
python ragas_evaluation.py
```

This evaluates the 16 answerable questions using the four selected metrics. The results are saved as CSV and JSON files.

Note: The `data` directory must exist and contain `raw_responses.json` before running the system and Ragas evaluation scripts.

## 6. Evaluation Results

The evaluation results, including individual metric scores, summary statistics, raw API responses and execution logs, are included in this repository.

The results and their interpretation are discussed in the accompanying evaluation report.
