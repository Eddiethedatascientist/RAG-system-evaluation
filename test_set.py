testing_set = [
    {
        "id": "Q01",
        "question": "How many encoder and decoder layers are used in the original transformer architecture?",
        "question_type": "facts",
        "answerable": True,
        "r_answer": "The original Transformer uses 6 identical layers in the encoder stack and 6 identical layers in the decoder stack.",
        "source": ["Attention Is All You Need"],
        "source_page": [3]
    },
    
    {
        "id": "Q02",
        "question": "Why does the Transformer use scaled dot-product attention instead of unscaled dot-product attention?",
        "question_type": "technical",
        "answerable": True,
        "r_answer": "For large key dimensions, dot products can become large in magnitude, pushing the softmax function into regions with extremely small gradients. Scaling by 1/sqrt(d_k) counteracts this effect.",
        "source": ["Attention Is All You Need"],
        "source_page": [4]
    },
    
    {
        "id": "Q03",
        "question": "How does the ReAct approach combine reasoning and acting in large language models, and what is the purpose of this combination?",
        "question_type": "concept",
        "answerable": True,
        "r_answer": "ReAct interleaves reasoning traces and task-specific actions. Reasoning helps the model formulate, track, and update action plans and handle exceptions, while actions allow it to interact with external sources or environments to gather additional information.",
        "source": ["ReAct: Synergizing Reasoning and Acting in Language Models"],
        "source_page": []
    },
    
    {
        "id": "Q04",
        "question": "What are the main limitations of reason-only and act-only approaches compared with ReAct in the HotpotQA example?",
        "question_type": "comparison",
        "answerable": True,
        "r_answer": "The reason-only approach can produce misinformation because it relies on limited internal knowledge without grounding itself in external information. The act-only approach can gather observations but lacks reasoning to synthesize them into a final answer. ReAct combines reasoning with actions and observations to produce a more interpretable and factually grounded solution trajectory.",
        "source": ["ReAct: Synergizing Reasoning and Acting in Language Models"],
        "source_page": []
    },
    
    {
        "id": "Q05",
        "question": "What is the definition of sufficient context in a RAG system?",
        "question_type": "concept",
        "answerable": True,
        "r_answer": "A context is sufficient if it contains enough information to construct a plausible, definitive answer to the query. It does not need to explicitly state the ground-truth answer, but it must provide the necessary information to derive a plausible answer.",
        "source": ["Sufficient Context: A New Lens on Retrieval Augmented Generation Systems"],
        "source_page": [3]
    },
    {
        "id": "Q06",
        "question": "How does the paper distinguish sufficient context from entailment?",
        "question_type": "technical",
        "answerable": True,
        "r_answer": "Entailment checks whether a specific given answer is supported by the question and context. Sufficient context instead checks whether there exists a plausible answer based on the question and context, without requiring the ground-truth answer to be known in advance. Therefore, entailment implies sufficient context, but sufficient context does not necessarily imply entailment of a particular ground-truth answer.",
        "source": ["Sufficient Context: A New Lens on Retrieval Augmented Generation Systems"],
        "source_page": [4]
    },
    {
        "id": "Q07",
        "question": "How accurately did Gemini 1.5 Pro classify sufficient context when used as a one-shot autorater?",
        "question_type": "facts",
        "answerable": True,
        "r_answer": "Gemini 1.5 Pro with one-shot prompting achieved 93% accuracy and an F1 score of 0.935 on a human-labeled dataset of 115 query-context-answer instances.",
        "source": ["Sufficient Context: A New Lens on Retrieval Augmented Generation Systems"],
        "source_page": [5]
    },
    {
        "id": "Q08",
        "question": "Why do the authors propose combining sufficient-context signals with model confidence for selective generation instead of simply making the model abstain whenever context is insufficient?",
        "question_type": "comparison",
        "answerable": True,
        "r_answer": "Simply abstaining whenever context is insufficient can reduce overall performance because models can still answer some questions correctly even with insufficient context, for example by using parametric knowledge or reasoning. The proposed selective generation method combines a sufficient-context signal with the model's self-rated confidence to predict potential hallucinations and control when the model should answer or abstain. This provides a more flexible accuracy-coverage trade-off.",
        "source": ["Sufficient Context: A New Lens on Retrieval Augmented Generation Systems"],
        "source_page": [9]
    },
    
    {
        "id": "Q09",
        "question": "What are the corpus size, number of queries, and top-k setting used to construct the full LIMIT dataset, and how many relevant documents exist in the 'small' version?",
        "question_type": "facts",
        "answerable": True,
        "r_answer": "The full LIMIT dataset uses a corpus of 50,000 documents, 1,000 queries, and a top-k setting of k = 2 (selecting 46 relevant documents because 46 choose 2 equals 1,035, the smallest combination count above 1,000). The 'small' version contains only those 46 relevant documents.",
        "source": ["On the Theoretical Limitations of Embedding-Based Retrieval"],
        "source_page": [7]
    },
    {
        "id": "Q10",
        "question": "What is the 'critical-n' point in the paper's free-embedding experiments, and what does it represent?",
        "question_type": "concept",
        "answerable": True,
        "r_answer": "The critical-n point is the threshold number of documents n for a given embedding dimension d and top-k setting at which direct gradient-descent optimization can no longer achieve 100% accuracy across all combinations of relevant document sets. It represents the empirical capacity limit of a single-vector embedding space to encode all possible top-k subsets.",
        "source": ["On the Theoretical Limitations of Embedding-Based Retrieval"],
        "source_page": [5, 6]
    },
    {
        "id": "Q11",
        "question": "How do single-vector dense embedding models, multi-vector/sparse models (like GTE-ModernColBERT and BM25), and a long-context reranker (Gemini 2.5 Pro) compare on the LIMIT benchmark, including the synonym variant?",
        "question_type": "comparison",
        "answerable": True,
        "r_answer": "Single-vector dense models perform poorly on standard LIMIT even at dimensions up to 4096 due to representational bottlenecks, though they retain some semantic matching ability when queries use synonyms. BM25 and GTE-ModernColBERT achieve much higher recall on standard LIMIT, but BM25 drops by nearly 90% on the synonym variant of LIMIT-small due to its reliance on exact lexical overlap. In contrast, Gemini 2.5 Pro acting as a long-context reranker solves 100% of LIMIT-small queries in a single forward pass because it is not constrained by single-vector dimensionality.",
        "source": ["On the Theoretical Limitations of Embedding-Based Retrieval"],
        "source_page": [8, 9, 10]
    },
    {
        "id": "Q12",
        "question": "How is the dimension lower bound in Theorem 1 derived using sphere packing, and what loss function and constraint are used in the free-embedding optimization experiments?",
        "question_type": "technical",
        "answerable": True,
        "r_answer": "In Theorem 1, unit query vectors for the M = (n choose k) distinct k-subsets with score margin gamma are pairwise separated by at least 2*gamma, meaning disjoint open balls of radius gamma around each query fit inside a ball of radius 1 + gamma; comparing their volumes yields d >= log(n choose k) / log(1 + 1/gamma). In the free-embedding experiments, query and document matrices are directly optimized using Adam with full-dataset batches, the InfoNCE loss function (treating all non-relevant documents as in-batch negatives), and projected gradient descent to keep vectors normalized on the unit sphere.",
        "source": ["On the Theoretical Limitations of Embedding-Based Retrieval"],
        "source_page": [4, 5]
    },
    
    {
        "id": "Q13",
        "question": "What are the two main components of the Transformer architecture?",
        "question_type": "facts",
        "answerable": True,
        "r_answer": "The Transformer consists of an encoder and a decoder. The encoder processes the input sequence into representations, while the decoder generates the output sequence using those representations and previously generated outputs.",
        "source": ["Attention Is All You Need"],
        "source_page": [3]
    },
    {
        "id": "Q14",
        "question": "Why does the Transformer use multi-head attention instead of a single attention function?",
        "question_type": "concept",
        "answerable": True,
        "r_answer": "Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions. A single attention function would be more limited in capturing these different relationships.",
        "source": ["Attention Is All You Need"],
        "source_page": [4]
    },
    {
        "id": "Q15",
        "question": "How does ReAct use external actions to improve the reasoning process of language models?",
        "question_type": "technical",
        "answerable": True,
        "r_answer": "ReAct interleaves reasoning traces with actions that interact with external environments or information sources. These actions provide observations that help the model gather evidence, update its reasoning, and adjust its plans.",
        "source": ["ReAct: Synergizing Reasoning and Acting in Language Models"],
        "source_page": []
    },
    {
        "id": "Q16",
        "question": "What performance improvements did ReAct report on ALFWorld and WebShop compared with the baselines?",
        "question_type": "facts",
        "answerable": True,
        "r_answer": "ReAct achieved an absolute success-rate improvement of 34 percentage points on ALFWorld and 10 percentage points on WebShop compared with the reported imitation and reinforcement-learning baselines.",
        "source": ["ReAct: Synergizing Reasoning and Acting in Language Models"],
        "source_page": []
    },
    
    {
        "id": "Q17",
        "question": "What is the current population of Finland?",
        "question_type": "facts",
        "answerable": False,
        "r_answer": "",
        "source": [],
        "source_page": []
    },
    {
        "id": "Q18",
        "question": "Who is the current CEO of OpenAI?",
        "question_type": "facts",
        "answerable": False,
        "r_answer": "",
        "source": [],
        "source_page": []
    },
    {
        "id": "Q19",
        "question": "What is the exact market price of NVIDIA stock today?",
        "question_type": "facts",
        "answerable": False,
        "r_answer": "",
        "source": [],
        "source_page": []
    },
    {
        "id": "Q20",
        "question": "What will be the most successful AI model in the year 2030?",
        "question_type": "concept",
        "answerable": False,
        "r_answer": "",
        "source": [],
        "source_page": []
    }
]