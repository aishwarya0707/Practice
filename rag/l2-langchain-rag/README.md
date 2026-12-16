# Stage 02 — Document Processing and RAG with LangChain

## 1. Business scenario

The initial Retrieval-Augmented Generation (RAG) application developed in Stage 01 has been successfully demonstrated to the support team.

However, the organization's knowledge base has expanded. It now contains lengthy troubleshooting manuals, policy documents, known issues and operational procedures in multiple file formats.

The existing approach of generating one embedding per document has several limitations:

- Relevant information may be located deep inside a document.
- Documents may exceed the embedding model's input limit.
- A single document may contain multiple unrelated topics.
- Retrieving entire documents may introduce unnecessary context.
- Identifying the exact source of an answer becomes difficult.

Your responsibility is to improve the existing RAG architecture using document processing, chunking, vector indexing and LangChain.

## 2. Learning objectives

By completing this assignment, you should understand:

- LangChain and its core components.
- Document loaders and the Document object.
- Different document chunking strategies.
- Chunk size and chunk overlap.
- Document metadata and source attribution.
- Embedding model integration.
- Vector stores and similarity search.
- Retrievers and prompt templates.
- LangChain Expression Language (LCEL).
- Retrieval evaluation and performance trade-offs.

## 3. Knowledge base

The `data/` directory contains synthetic enterprise support documents.

| Document | Format |
|---|---|
| claim_processing_manual.pdf | PDF |
| payment_troubleshooting_guide.pdf | PDF |
| access_management_policy.md | Markdown |
| application_troubleshooting.md | Markdown |
| incident_escalation_policy.txt | Text |
| known_issues.txt | Text |

Explore the documents before starting implementation.

## 4. Expected architecture

```text
OFFLINE INDEXING

Documents
    |
Document Loaders
    |
Text Splitting
    |
Embedding Model
    |
FAISS Vector Store


ONLINE RETRIEVAL

User Question
    |
Retriever
    |
Relevant Chunks
    |
Prompt Template
    |
Large Language Model
    |
Answer with Sources
```

## 5. Implementation tasks

### Task 1 — Document loading

Use appropriate LangChain document loaders to load PDF, Markdown and text files.

Understand:

- How different file formats are processed.
- How PDF pages are represented.
- What `page_content` and `metadata` contain.
- How document loaders differ from manual file reading.

Ensure every document contains source metadata.

### Task 2 — Implement chunking strategies

Implement the following document processing strategies:

1. Whole-document processing without chunking.
2. Fixed-size character chunking.
3. Recursive character chunking.
4. Structure-based chunking using document headings where available.

For the whole-document baseline, combine pages belonging to the same PDF before embedding.

For structure-based chunking, use recursive splitting as a fallback for documents without reliable headings or sections.

Do not assume that a PDF's visual headings are automatically preserved during text extraction.

### Task 3 — Preserve metadata

Each chunk should contain appropriate metadata:

- Source filename.
- Page number, where applicable.
- Section name, where available.
- Unique chunk identifier.
- Chunking strategy.

Metadata must remain accessible after retrieval.

Do not invent page numbers or section names when they are unavailable.

### Task 4 — Embedding model integration

Use LangChain's Hugging Face embedding integration with the following model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

Understand:

- Embedding dimensions.
- Maximum input sequence length.
- Document and query embeddings.
- Embedding normalization.
- The relationship between chunk size and embedding input limits.

Use the same embedding model across all experiments to ensure a fair comparison.

### Task 5 — Create a vector store

Use Facebook AI Similarity Search (FAISS) through LangChain.

Implement functionality to:

- Create a vector index from processed documents.
- Save the index locally.
- Reload an existing index.
- Perform similarity search.
- Retrieve the associated content and metadata.

Maintain separate indexes for different chunking configurations.

Only reload indexes that you created or explicitly trust.

### Task 6 — Implement retrieval

Use the LangChain retriever interface to retrieve relevant chunks for a given question.

Make the number of retrieved chunks configurable.

Display:

- Retrieved content.
- Source filename.
- Page or section information.
- Similarity score, where available.

Understand the difference between a similarity score and a distance score before interpreting the results.

### Task 7 — Implement prompt templates

Use LangChain's prompt template components.

The prompt should instruct the model to:

- Answer using the retrieved context.
- Avoid inventing information.
- Clearly communicate when information is unavailable.
- Include relevant source references.

### Task 8 — Build the RAG chain

Integrate the following components:

- Retriever.
- Context formatting.
- Prompt template.
- Chat model.
- Output parser.

Use LangChain Expression Language (LCEL) to construct the generation pipeline.

Ensure the application supports multiple questions without rebuilding the vector index for every request.

### Task 9 — Implement retrieval evaluation

Reuse or adapt the evaluation concepts implemented in Stage 01.

Calculate:

- Hit Rate@K.
- Precision@K.
- Recall@K.
- Mean Reciprocal Rank (MRR)@K.

Evaluate at K = 1, 3 and 5.

Unlike Stage 01, retrieving the correct filename alone is not sufficient.

A retrieved chunk should contain relevant supporting evidence for the question.

Use the expected evidence provided in the evaluation dataset to determine relevance.

Document how duplicate or overlapping chunks are handled.

Exclude unanswerable questions from standard retrieval metric averages and evaluate abstention separately.

### Task 10 — Evaluate answer quality

Manually evaluate generated answers using:

- Faithfulness.
- Answer relevance.
- Answer correctness.
- Source attribution.
- Abstention.

Identify examples where retrieval succeeds but generation fails, and where retrieval fails and affects generation.

## 6. Mandatory experiments

Perform the following experiments.

| Experiment | Strategy | Chunk size | Overlap |
|---|---|---:|---:|
| E1 | Whole document | N/A | N/A |
| E2 | Fixed-size | 512 | 0 |
| E3 | Recursive | 256 | 0 |
| E4 | Recursive | 512 | 0 |
| E5 | Recursive | 512 | 50 |
| E6 | Recursive | 1024 | 100 |
| E7 | Structure-based | Section dependent | Configurable |

Chunk sizes and overlaps are measured in characters.

For every experiment, record:

- Total chunks generated.
- Index creation time.
- Retrieval latency.
- Retrieved context size.
- Hit Rate@K.
- Precision@K.
- Recall@K.
- MRR@K.

Keep the embedding model, evaluation questions and similarity configuration consistent.

Measure retrieval latency separately from embedding initialization, index creation and answer generation.

### Questions to investigate

- Does smaller chunk size always improve retrieval?
- Does chunk overlap improve retrieval quality?
- Can excessive overlap introduce redundant results?
- Does increasing K always improve answer quality?
- Can a document be relevant while its retrieved chunk is irrelevant?
- Which strategy works best for this dataset and why?

There is no predefined winning strategy or expected metric score. Your conclusions must be supported by your actual observations.

## 7. Project structure

```text
stage-02-langchain-rag/
├── data/
├── evaluation/
│   └── evaluation_dataset.json
├── rag.py
├── evaluate.py
├── README.md
├── INTERVIEW.md
├── RESULTS.md
├── requirements.txt
└── .env.example
```

## 8. Environment setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local `.env` file using `.env.example` as a reference.

Never commit API keys or credentials.

Run the application:

```bash
python rag.py
```

Run retrieval evaluation:

```bash
python evaluate.py
```

Retrieval evaluation should not require calls to the generation model.

## 9. Restrictions

- Do not hardcode answers or retrieval results.
- Do not modify the evaluation dataset to improve metric scores.
- Do not modify the original knowledge base.
- Do not change the provided function signatures.
- Do not commit API keys, virtual environments or generated vector indexes.
- Do not use hybrid search or reranking.
- Do not use automated RAG evaluation frameworks for this stage.
- Do not rebuild embeddings unnecessarily for every question.

You are encouraged to explore official documentation and understand the components before implementing them.

## 10. Deliverables

Complete the following files:

- `rag.py` — RAG implementation.
- `evaluate.py` — Retrieval evaluation.
- `RESULTS.md` — Experimental results, observations and failure analysis.
- `INTERVIEW.md` — Answers to interview questions.

Do not modify this README.

## 11. Acceptance criteria

Your submission will be reviewed based on:

- Functional correctness.
- Understanding of the implementation.
- Appropriate usage of LangChain components.
- Correct calculation of evaluation metrics.
- Ability to interpret experimental results.
- Identification of limitations and failure scenarios.
- Ability to explain technical decisions during a discussion.

No minimum metric threshold is imposed. Reporting poor results with a correct explanation is preferable to reporting impressive results without understanding them.

## 12. Think beyond this assignment

Consider the following scenarios:

- What happens when semantic search fails to retrieve an exact error code?
- What happens when multiple retrieved chunks contain similar information?
- What happens when the most relevant chunk appears at the bottom of the retrieved results?
- What happens when a document contains a large table spanning multiple pages?
- How would you improve retrieval without simply increasing K?

These problems will be explored in upcoming assignments.