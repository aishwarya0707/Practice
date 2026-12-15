# Stage 01 | Interview Preparation

> A working implementation demonstrates what you built. Your explanation demonstrates what you understand.

Complete this questionnaire after implementing and evaluating your RAG application.

## Instructions

- Answer in your own words.
- Keep answers clear and technically accurate.
- Use examples wherever applicable.
- Relate answers to your implementation.
- Be prepared for follow-up questions.
- Do not simply copy definitions from documentation.

---

## Section A — RAG Fundamentals

### Q01. What is Retrieval-Augmented Generation (RAG), and why do we need it when we already have Large Language Models?

**Answer:**

### Q02. Explain the complete architecture of the RAG application you implemented.

**Answer:**

### Q03. What is the difference between RAG and fine-tuning? When would you choose RAG?

**Answer:**

### Q04. Does RAG completely eliminate hallucinations? Explain why.

**Answer:**

### Q05. What is chunking, and why might it be required in a RAG application?

**Answer:**

---

## Section B — Embeddings

### Q06. What is an embedding? How does it represent text?

**Answer:**

### Q07. What is the difference between an embedding model and a generation model? Can one replace the other?

**Answer:**

### Q08. Which embedding model did you use, and why did you use it?

**Answer:**

### Q09. What does a 384-dimensional embedding mean? What are the trade-offs of higher and lower embedding dimensions?

**Answer:**

### Q10. Why should document embeddings and query embeddings generally be generated using the same embedding model?

**Answer:**

### Q11. What is semantic search? How is it different from keyword-based search?

**Answer:**

---

## Section C — Similarity and Retrieval

### Q12. What is cosine similarity? Explain how you implemented it.

**Answer:**

### Q13. What do cosine similarity scores of 1, 0 and -1 represent?

**Answer:**

### Q14. What is the difference between cosine similarity, dot product and Euclidean distance? How would you select a similarity metric?

**Answer:**

### Q15. What happens when one of the vectors has zero magnitude?

**Answer:**

### Q16. What is Top K retrieval? Does a higher similarity score always guarantee that a document contains the correct answer?

**Answer:**

### Q17. What is the time complexity of your retrieval implementation? What happens when the number of documents increases significantly?

**Answer:**

---

## Section D — Prompting and Generation

### Q18. How did you construct the prompt for your RAG application?

**Answer:**

### Q19. What is the difference between a system prompt and a user prompt?

**Answer:**

### Q20. What is a context window? What happens when the input exceeds the model's supported context length?

**Answer:**

### Q21. What is temperature in a Large Language Model? Does lowering temperature guarantee factual correctness?

**Answer:**

### Q22. How does your application handle questions whose answers are unavailable in the knowledge base?

**Answer:**

---

## Section E — Retrieval Evaluation

### Q23. What is ground truth in RAG evaluation? How did you use it in your implementation?

**Answer:**

### Q24. Explain Precision@K and Recall@K with a simple example.

**Answer:**

### Q25. What is the difference between Hit Rate@K and Recall@K?

**Answer:**

### Q26. What is Mean Reciprocal Rank (MRR)? Why do we need it when we already have Hit Rate?

**Answer:**

### Q27. What happens to precision, recall and MRR when K increases?

**Answer:**

### Q28. Can retrieval evaluation be performed without a Large Language Model? Why did you exclude questions without relevant documents from retrieval metric averages?

**Answer:**

---

## Section F — Generation Evaluation

### Q29. Explain the difference between faithfulness, answer relevance and answer correctness.

**Answer:**

### Q30. Can an answer be faithful but factually incorrect? Explain with an example.

**Answer:**

### Q31. Can retrieval metrics be perfect while the generated answer is incorrect? What could cause this?

**Answer:**

### Q32. What is abstention? Why is it important in enterprise RAG applications?

**Answer:**

---

## Section G — Project-Based Discussion

### Q33. Explain your project from both a business and a technical perspective. What problem does it solve, and how does your implementation solve it?

**Answer:**

### Q34. How did you evaluate your application? What were your actual retrieval scores, and how did you select a suitable Top K value?

Refer to your experiment results.

**Answer:**

### Q35. What are the limitations of your current implementation? What improvements would you consider before deploying it in production?

**Answer:**

---

## Bonus — Think Like an AI Engineer

These questions are exploratory. You are not expected to implement their solutions yet.

### B01. Your embedding model has a limited input length, but a knowledge document contains 100 pages. How would you handle this?

**Answer:**

### B02. Your application contains one million documents. Would comparing the query embedding against every document still be practical?

**Answer:**

### B03. Your semantic search fails to retrieve a document containing an exact error code. What alternative approaches would you investigate?

**Answer:**

### B04. Your application retrieves relevant documents, but the most useful document is consistently ranked last. How would you investigate this problem?

**Answer:**

### B05. You are asked to evaluate 10,000 generated answers. How would you approach evaluation without manually reading every answer?

**Answer:**
