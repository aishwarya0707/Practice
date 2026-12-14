# Stage 01 | RAG from Scratch

> Build it. Understand it. Evaluate it. Explain it.

**Difficulty:** Beginner  
**Prerequisites:** Basic Python, functions, lists, dictionaries and APIs.

---

## The Challenge

You have joined the AI Engineering team of a gaming support organization.

Every day, support engineers investigate issues related to claim validation, payment failures, account access and application errors.

The organization already has troubleshooting documents, but engineers spend considerable time manually searching through them.

Your challenge is to build an AI-powered knowledge assistant that can retrieve relevant information from these documents and generate accurate, grounded answers.

You will build your first Retrieval-Augmented Generation (RAG) pipeline without relying on orchestration frameworks or vector databases.

## What You Will Learn

- How text is represented as numerical vectors.
- How embedding models work.
- How semantic search retrieves relevant information.
- How cosine similarity is calculated.
- How retrieved information is provided to a language model.
- How to measure retrieval and generation quality.
- How to identify limitations in a RAG application.

## Architecture

```text
DOCUMENT PREPARATION

Knowledge Documents
        |
        v
Document Loader
        |
        v
Embedding Model
        |
        v
Document Embeddings


QUERY PROCESSING

User Question
        |
        v
Query Embedding
        |
        v
Similarity Calculation
        |
        v
Top K Documents
        |
        v
Prompt Construction
        |
        v
Large Language Model
        |
        v
Generated Answer
```

## Project Structure

```text
stage-01-basic-rag/
|
|-- README.md
|-- INTERVIEW.md
|-- RESULTS.md
|-- requirements.txt
|-- .env.example
|-- rag.py
|-- evaluate.py
|
|-- data/
|   |-- claim_validation.txt
|   |-- payment_failure.txt
|   |-- claim_status.txt
|   |-- access_management.txt
|   |-- application_errors.txt
|   |-- incident_escalation.txt
|
|-- evaluation/
    |-- evaluation_dataset.json
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| NumPy | Numerical and vector operations |
| Sentence Transformers | Embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| OpenAI | Answer generation |
| python-dotenv | Environment configuration |

## Getting Started

Navigate to the assignment directory before executing the following commands.

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure environment variables

Create a `.env` file using `.env.example` as a reference.

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

Use an OpenAI model available to your account.

Never commit your API key or `.env` file to the repository.

An internet connection may be required for the initial embedding model download.

---

## Part A — Build the RAG Pipeline

Starter code is provided in `rag.py`.

Complete the functions by following the requirements below.

### Task 01 — Document Loading

```python
load_documents(directory)
```

Requirements:

- Read all `.txt` files from the given directory.
- Use UTF-8 encoding.
- Ignore unsupported file types.
- Preserve the filename as metadata.

Expected output structure:

```python
[
    {
        "source": "claim_validation.txt",
        "content": "Document content..."
    }
]
```

For this assignment, each document is treated as a single retrieval unit.

### Task 02 — Embedding Generation

```python
generate_embeddings(texts, model)
```

Requirements:

- Accept a list of texts and an initialized embedding model.
- Use the model's `encode()` method.
- Return a two-dimensional NumPy array.
- Preserve the order of input texts.

Use the `all-MiniLM-L6-v2` embedding model.

For six documents, the expected embedding shape is:

```text
(6, 384)
```

### Task 03 — Cosine Similarity

```python
cosine_similarity(vector_a, vector_b)
```

Implement cosine similarity manually using NumPy.

```text
Cosine Similarity = Dot Product(A, B)
                    -----------------
                    Norm(A) * Norm(B)
```

Requirements:

- Calculate the dot product.
- Calculate the magnitude of both vectors.
- Return the cosine similarity score.
- Return `0.0` if either vector has zero magnitude.

Do not use a prebuilt cosine similarity function.

### Task 04 — Document Retrieval

```python
retrieve_documents(
    query_embedding,
    document_embeddings,
    documents,
    top_k=3
)
```

Requirements:

- Compare the query embedding against every document embedding.
- Associate similarity scores with their corresponding documents.
- Sort documents by similarity in descending order.
- Return the top K documents.
- Return all available documents when K exceeds the document count.
- Return an empty list when K is zero.

Expected output structure:

```python
[
    {
        "source": "payment_failure.txt",
        "content": "Document content...",
        "score": 0.85
    }
]
```

The similarity score shown above is illustrative.

### Task 05 — Prompt Construction

```python
build_prompt(question, retrieved_documents)
```

Construct a prompt containing:

- Instructions for the language model.
- Retrieved document content.
- Source filenames.
- User question.

The language model should be instructed to answer using only the provided context and acknowledge when sufficient information is unavailable.

You are responsible for designing the prompt.

### Task 06 — Answer Generation

```python
generate_answer(prompt, client, model_name)
```

Requirements:

- Use the provided OpenAI client.
- Invoke the Chat Completions API.
- Pass the model name and constructed prompt.
- Extract and return the generated answer as a string.

### Task 07 — Pipeline Integration

```python
main()
```

Integrate all the implemented components.

The application should:

1. Load environment variables.
2. Initialize the embedding model and OpenAI client.
3. Load the knowledge documents.
4. Generate document embeddings.
5. Accept a user question.
6. Generate the query embedding.
7. Retrieve the top K documents.
8. Construct the prompt.
9. Generate and display the answer.

Display retrieved source filenames and similarity scores alongside the generated answer.

Generate document embeddings once during application initialization.

---

## Part B — Evaluate the Retrieval Pipeline

A working application is not necessarily a good application.

You must measure how effectively your system retrieves relevant information.

An evaluation dataset is provided in:

```text
evaluation/evaluation_dataset.json
```

Each evaluation record contains:

```json
{
    "id": 1,
    "question": "What does CLM-103 mean?",
    "expected_sources": [
        "claim_validation.txt"
    ],
    "expected_answer": "CLM-103 indicates a duplicate claim. Check the existing claim records before proceeding."
}
```

The expected sources and answers represent the ground truth.

Implement the following metrics in `evaluate.py`.

### Task 08 — Hit Rate@K

Measures how frequently at least one relevant document appears within the top K retrieval results.

For an individual question:

```text
Hit@K = 1 if a relevant document is retrieved
        0 otherwise
```

Across multiple questions:

```text
Hit Rate@K = Total Hits / Total Evaluated Questions
```

### Task 09 — Precision@K

Measures the proportion of top K retrieval positions occupied by relevant documents.

```text
Precision@K = Relevant Documents Retrieved / K
```

### Task 10 — Recall@K

Measures how many of the expected relevant documents were retrieved.

```text
Recall@K = Relevant Documents Retrieved
           ----------------------------
           Total Expected Relevant Documents
```

### Task 11 — Mean Reciprocal Rank (MRR@K)

Measures how early the first relevant document appears in the retrieval results.

```text
Reciprocal Rank = 1 / Rank of First Relevant Document
```

If no relevant document is retrieved within the top K results, the reciprocal rank is zero.

```text
MRR@K = Sum of Reciprocal Ranks
        ----------------------
        Total Evaluated Questions
```

### Evaluation Example

Expected relevant documents:

```text
payment_failure.txt
incident_escalation.txt
```

Retrieved documents:

```text
Rank 1: claim_status.txt
Rank 2: payment_failure.txt
Rank 3: application_errors.txt
```

| Metric | Calculation | Result |
|---|---|---:|
| Hit@3 | At least one relevant document | 1.00 |
| Precision@3 | 1 / 3 | 0.33 |
| Recall@3 | 1 / 2 | 0.50 |
| Reciprocal Rank@3 | 1 / 2 | 0.50 |

### Task 12 — Retrieval Evaluation Pipeline

Implement the remaining functions in `evaluate.py`.

Requirements:

- Load the evaluation dataset.
- Reuse the existing functions from `rag.py`.
- Generate embeddings for evaluation questions.
- Retrieve relevant documents.
- Compare retrieved sources with expected sources.
- Calculate individual metric scores.
- Calculate average metrics across evaluated questions.

Evaluation conventions:

- Assume K is a positive integer.
- Assume retrieved source names are unique.
- Use K as the denominator for Precision@K.
- Exclude questions without expected sources from retrieval metric averages.
- Evaluate unanswerable questions separately.
- Do not invoke the language model during retrieval evaluation.

Expected output structure:

```python
{
    "total_questions": 15,
    "evaluated_questions": 14,
    "skipped_questions": 1,
    "top_k": 3,
    "hit_rate": 0.93,
    "precision": 0.33,
    "recall": 0.89,
    "mrr": 0.81
}
```

These scores are illustrative. Your actual results may differ.

---

## Part C — Experiment and Evaluate

### Experiment 01 — Retrieval Quality

Execute retrieval evaluation with:

```text
K = 1, 2, 3, 5
```

Observe how each metric changes.

Identify which K value provides a suitable balance between retrieving relevant information and avoiding unnecessary context.

Record your actual results in `RESULTS.md`.

### Experiment 02 — Generation Quality

Manually evaluate generated answers using the following criteria.

| Metric | Description |
|---|---|
| Faithfulness | Whether the answer is supported by the retrieved context |
| Answer Relevance | Whether the answer addresses the user's question |
| Answer Correctness | Whether the answer agrees with the expected answer |
| Abstention | Whether the model acknowledges unavailable information |

For this assignment, use a simplified binary scoring approach:

- 1 — Satisfies the criterion.
- 0 — Does not satisfy the criterion.

These are simplified manual evaluation criteria, not standardized automated evaluation metrics.

Evaluate at least five questions, including one multi-document question and the unanswerable question.

Record the generated answers, scores and observations in `RESULTS.md`.

### Experiment 03 — Explore Failure Cases

Try asking:

- A question containing an exact error code.
- A question using different wording from the knowledge documents.
- A question requiring information from multiple documents.
- A question whose answer is unavailable.

Observe where the system succeeds and where it struggles.

Do not modify the evaluation dataset to improve your scores.

---

## Running the Application

Execute the RAG pipeline:

```bash
python rag.py
```

Example question:

```text
What should I do when a payment gateway times out?
```

Expected answer:

```text
Wait for 15 minutes and verify the transaction status.
```

The exact wording may vary.

Execute retrieval evaluation:

```bash
python evaluate.py
```

Retrieval evaluation does not require an OpenAI API call.

## Implementation Rules

- Do not use LangChain or LangGraph.
- Do not use vector databases.
- Do not use prebuilt cosine similarity implementations.
- Do not use automated RAG evaluation frameworks.
- Do not hardcode answers or evaluation scores.
- Do not use ground truth information during retrieval or generation.
- Do not modify the provided function signatures.
- Do not modify the knowledge documents or evaluation dataset.
- Do not commit credentials.

You are encouraged to use official documentation and understand every line of code you implement.

## Deliverables

Complete the following files:

| File | Expected Deliverable |
|---|---|
| `rag.py` | Working RAG implementation |
| `evaluate.py` | Working retrieval evaluation |
| `RESULTS.md` | Actual experiment results and observations |
| `INTERVIEW.md` | Answers to interview questions |

The assignment is considered complete when:

- The RAG pipeline executes successfully.
- All four retrieval metrics are implemented.
- Retrieval experiments are completed.
- Generation quality is manually evaluated.
- Failure cases are explored.
- Interview questions are answered.
- A Pull Request is submitted according to the repository's contribution guidelines.

Do not modify this README. All learner-specific answers and observations belong in the designated submission files.

---

## Beyond the Challenge

Your application works with six small documents.

Now imagine receiving the following message from your project manager:

> Our initial demonstration was successful. We want to extend this application to our complete enterprise knowledge base. The new documents include lengthy PDFs, technical manuals and troubleshooting guides. Some documents contain hundreds of pages.

Your current approach generates one embedding for every document.

But what happens when the answer exists in a single paragraph of a 100-page document?

What happens when the relevant information is located near the end of a document that exceeds the embedding model's input limit?

What if two sections of the same document discuss completely different topics?

Will retrieving the entire document provide useful context, or will it introduce unnecessary information?

Before moving forward, think about how you would redesign your document preparation and retrieval process.

Do not implement these improvements yet.

**Your first RAG pipeline is complete. But is it ready for real-world documents?**

We will find out in the next stage.
