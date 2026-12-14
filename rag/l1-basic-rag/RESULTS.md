# Stage 01 | Experiment Results

## 1. Learner Details

| Field | Details |
|---|---|
| Name | |
| Completion Date | |
| Python Version | |
| Embedding Model | |
| Generation Model | |

## 2. Implementation Summary

| Property | Value |
|---|---|
| Number of documents loaded | |
| Embedding dimensions | |
| Document embedding shape | |
| Number of evaluation questions | |
| Number of evaluated questions | |
| Number of skipped questions | |

## 3. Retrieval Evaluation

Record the actual scores obtained from your implementation.

| Top K | Hit Rate@K | Precision@K | Recall@K | MRR@K |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 5 | | | | |

### Observations

**Which K value produced the highest precision?**

**Which K value produced the highest recall?**

**How did MRR change as K increased?**

**Which K value would you select for this application and why?**

## 4. Generation Evaluation

Evaluate at least five questions from the provided dataset, including a multi-document question and the unanswerable question.

Scoring convention:

- 1 — Satisfies the criterion.
- 0 — Does not satisfy the criterion.

### Evaluation Summary

| Question ID | Faithfulness | Relevance | Correctness |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

### Detailed Evaluation

Repeat the following format for each evaluated question.

**Question ID:**

**Question:**

**Retrieved Sources:**

**Generated Answer:**

**Expected Answer:**

**Faithfulness Score:**

**Relevance Score:**

**Correctness Score:**

**Reason for Assigned Scores:**

## 5. Abstention Evaluation

**Question:**

**Retrieved Sources:**

**Generated Answer:**

**Expected Answer:**

**Did the application correctly acknowledge unavailable information?**

**Abstention Score (0 or 1):**

**Observations:**

## 6. Failure Case Analysis

Explore different types of queries.

| Scenario | Query Used | Outcome | Observations |
|---|---|---|---|
| Exact error code | | | |
| Semantic query | | | |
| Multi-document query | | | |
| Unanswerable query | | | |

### Describe one retrieval or generation failure you observed.

### What do you think caused the failure?

### What improvements would you investigate?

If you did not observe a failure, describe the cases you tested and explain a potential failure scenario.

## 7. Implementation Challenges

### What difficulties did you encounter during implementation?

### How did you resolve them?

### What was the most important concept you learned?

## 8. Final Submission Checklist

- [ ] Document loading implemented.
- [ ] Embedding generation implemented.
- [ ] Cosine similarity implemented manually.
- [ ] Document retrieval implemented.
- [ ] Prompt construction implemented.
- [ ] Answer generation implemented.
- [ ] Complete RAG pipeline working.
- [ ] Retrieval evaluation metrics implemented.
- [ ] Top K experiments completed.
- [ ] Generation evaluation completed.
- [ ] Abstention evaluated.
- [ ] Failure cases explored.
- [ ] Interview questions answered.
- [ ] No credentials committed.
- [ ] Pull Request submitted.
