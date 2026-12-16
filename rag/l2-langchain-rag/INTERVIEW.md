# Stage 02 — Interview Preparation

## Instructions

Answer the following questions in your own words after completing the assignment.

- Use simple examples wherever applicable.
- Relate your answers to your implementation.
- Support experimental conclusions with actual results.
- Explain why you selected a particular approach.
- Do not simply copy definitions from documentation.
- Be prepared for follow-up questions during the review.

---

## 1. LangChain Fundamentals

1. What is LangChain? Why do we need it when we can implement RAG using Python directly?

2. What are the advantages and disadvantages of using LangChain?

3. What are the major LangChain components used in your application?

4. What is a LangChain Document object? What is the difference between `page_content` and `metadata`?

5. What is LangChain Expression Language (LCEL)? How does the pipe operator work?

6. What is a Runnable in LangChain? Explain `RunnablePassthrough`, `RunnableLambda` and `RunnableParallel` with simple examples.

7. What is the difference between `invoke()`, `batch()`, `stream()` and `ainvoke()`?

8. What is an output parser? Why did you use one in your implementation?

---

## 2. Document Loading and Processing

9. What is a document loader? How is it different from manually reading a file using Python?

10. How did you load PDF, Markdown and text documents in your implementation?

11. How does a PDF document loader represent individual pages?

12. What challenges might you encounter when extracting content from scanned PDFs?

13. What is document metadata? Why is it important in RAG?

14. How would you process a document containing text, images and tables?

15. What happens when a table spans multiple PDF pages? How would you preserve its headers, rows and relationships?

16. How would you identify and process updated documents without reprocessing the entire knowledge base?

---

## 3. Chunking Strategies

17. Why do we need chunking in RAG?

18. What happens when relevant information is located near the end of a 100-page document?

19. What happens when a document exceeds the embedding model's maximum input length?

20. Explain the differences between fixed-size, recursive, structure-based and semantic chunking.

21. How does RecursiveCharacterTextSplitter work?

22. What is the difference between character-based and token-based chunking?

23. What is chunk overlap? Why is it required?

24. What are the disadvantages of very small chunks?

25. What are the disadvantages of very large chunks?

26. Can excessive chunk overlap negatively affect retrieval? Explain with an example.

27. How would you determine the optimal chunk size for a new knowledge base?

28. What happens when important information is split across two chunks?

29. How would you perform structure-based chunking when a document does not contain reliable headings?

30. Which chunking strategy performed best in your implementation? Explain using your actual evaluation results.

---

## 4. Embedding Models

31. What is an embedding? What does each dimension of an embedding represent?

32. Which embedding model did you use? Why did you select it?

33. What is the difference between an embedding model and a generation model?

34. What happens when we use embeddings with higher or lower dimensions?

35. What is the maximum input sequence length of your embedding model? How does it influence your chunking strategy?

36. What is the difference between `embed_documents()` and `embed_query()`?

37. What is embedding normalization? Why might we normalize embeddings?

38. What are cosine similarity, Euclidean distance and dot product? When would you use them?

39. Can changing the embedding model affect retrieval quality even when the documents and questions remain unchanged?

40. Can we generate document embeddings using one model and query embeddings using another model? Explain the conditions under which this might work.

41. What happens to existing vector indexes when the embedding model is changed?

---

## 5. Vector Stores and FAISS

42. What is a vector store? Why do we need it?

43. What is Facebook AI Similarity Search (FAISS)? Why did you use it?

44. Is FAISS a complete vector database? Explain the difference between a vector search library and a vector database.

45. What is the difference between exact nearest-neighbor search and approximate nearest-neighbor search?

46. What happens internally when you create a FAISS vector store from LangChain Documents?

47. How does the vector index maintain the relationship between embeddings, document content and metadata?

48. How did you persist and reload your vector index?

49. What are the security risks associated with loading serialized FAISS document-store files?

50. What happens if the knowledge base changes but the application continues using an old vector index?

51. How much raw memory would one million embeddings of 384 dimensions require if each dimension uses a 32-bit floating-point number? What additional memory overhead might exist?

---

## 6. Retrieval and RAG Pipeline

52. What is a retriever? How is it different from a vector store?

53. What is Top-K retrieval? How did you determine the value of K?

54. Does increasing K always improve answer quality?

55. What is the difference between similarity scores and distance scores? Does a higher score always indicate a better match?

56. How does your application retrieve relevant chunks and pass them to the generation model?

57. How did you preserve retrieved documents alongside the generated answer?

58. Why should retrieval not be executed again simply to display sources?

59. What happens when the retriever returns irrelevant documents?

60. What happens when the retriever finds the correct document but retrieves the wrong section?

61. How would you handle a question requiring information from multiple documents?

62. How would you handle a question whose answer is not present in the knowledge base?

63. Does instructing the model to answer only from the provided context completely prevent hallucination?

---

## 7. Evaluation and Experimentation

64. Why should retrieval and generation be evaluated separately?

65. What is the difference between document-level and evidence-level evaluation?

66. Explain Hit Rate, Precision, Recall and Mean Reciprocal Rank (MRR) with a simple example.

67. What is Evidence Recall? How is it different from conventional document-level Recall?

68. Can a retrieval system have high precision but low recall? Explain with an example.

69. How do overlapping chunks affect precision and evidence recall?

70. Why did we exclude unanswerable questions from standard retrieval metric calculations?

71. What are the limitations of exact text matching when evaluating retrieved evidence?

72. What is the difference between faithfulness, answer relevance and answer correctness?

73. Can an answer be faithful to the retrieved context but factually incorrect?

74. What is the difference between retrieval latency and end-to-end response latency?

75. How did you ensure that the comparison between chunking strategies was fair?

76. What happens if your retrieval metrics improve but generated answer quality decreases?

77. Why might whole-document retrieval achieve high evidence recall while still being unsuitable for production?

78. What limitations did you observe in your evaluation dataset and evaluation methodology?

---

## 8. Scenario-Based Interview Questions

79. Your RAG application retrieves relevant information for natural-language questions but fails for exact error codes. What could be the reason?

80. A user asks a question whose answer exists in a single paragraph of a 100-page document. How would you design the retrieval pipeline?

81. Two sections of the same document discuss completely different topics. How would you ensure that only the relevant information is retrieved?

82. Your knowledge base contains two versions of the same policy with conflicting information. How would you prevent outdated answers?

83. Your RAG application provides incorrect financial information to a user. How would you investigate whether the issue originated during document processing, retrieval or generation?

84. Your application takes 10 seconds to generate a response. How would you identify which component is causing the delay?

85. The correct information is retrieved, but the generation model still produces an incorrect answer. How would you diagnose and improve the system?

86. Your knowledge base grows from 10 documents to 100,000 documents. What changes would you consider in your architecture?

87. Multiple users access your RAG application simultaneously. Should the application initialize the embedding model and load the vector index separately for every request? Explain.

88. Your knowledge base contains confidential documents accessible only to specific departments. How would you prevent unauthorized information from being retrieved?

---

## 9. Project Discussion

Prepare to explain your implementation as if you were presenting it during a client interview.

89. Explain your business problem and why the Stage 01 implementation was insufficient.

90. Explain your complete Stage 02 architecture, from document ingestion to answer generation.

91. What technical decisions did you make during implementation, and why?

92. Which experiment produced the best results? What trade-offs did you observe?

93. Describe one retrieval failure and explain its root cause.

94. Describe one generation failure and explain its root cause.

95. What improvements would you prioritize before deploying this application into production?

---

## 10. Explore Before the Next Assignment — Optional

These concepts are not required for the current implementation.

96. What is sparse retrieval? How is it different from dense retrieval?

97. What is hybrid search? Why might it outperform dense retrieval alone?

98. What is reranking? Why might we need it after initial retrieval?

99. What is Reciprocal Rank Fusion (RRF)?

100. What is RAGAS? How might it help evaluate retrieval and generation quality?

---

## Review Expectations

You are not expected to memorize every answer.

During the review, you should be able to:

- Explain your implementation without depending entirely on the source code.
- Justify your technical decisions.
- Interpret actual experimental results.
- Identify limitations and failure scenarios.
- Explain how you would improve the application.

Questions related to advanced production scenarios are intended to assess your reasoning and awareness. You are not required to implement those features in this assignment.