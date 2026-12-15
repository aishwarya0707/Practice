import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer
from rag import (
    load_documents,
    generate_embeddings,
    retrieve_documents
)


def load_evaluation_dataset(file_path):
    """
    Load the evaluation dataset from a JSON file.

    Returns:
        List of evaluation question dictionaries.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        evaluation_data = json.load(file)
    return evaluation_data


def hit_at_k(retrieved_sources, expected_sources, k):
    """
    Check whether at least one relevant document
    exists among the top K retrieved documents.

    Returns:
        1 if a relevant document is found, otherwise 0.
    """

    # TODO: Select the top K retrieved sources.
    top_k_retrieved = retrieved_sources[:k]

    # TODO: Check whether any expected source is present.
    for i in expected_sources:
        if i in top_k_retrieved:
            return 1
    # TODO: Return 1 or 0.

    return 0


def precision_at_k(retrieved_sources, expected_sources, k):
    """
    Calculate the proportion of relevant documents
    among the top K retrieval positions.

    Returns:
        Float between 0 and 1.
    """
    count_relevant = 0
    # TODO: Select the top K retrieved sources.
    top_k_retrieved = retrieved_sources[:k]
    # TODO: Count the relevant documents.
    for i in expected_sources:
        if i in top_k_retrieved:
           count_relevant +=1

    # TODO: Divide the relevant document count by K.
    return count_relevant / k if k > 0 else 0


def recall_at_k(retrieved_sources, expected_sources, k):
    """
    Calculate the proportion of expected relevant
    documents retrieved within the top K results.

    Returns:
        Float between 0 and 1.
    """
    count_relevant = 0
    # TODO: Select the top K retrieved sources.
    top_k_retrieved = retrieved_sources[:k]

    # TODO: Count the relevant documents retrieved.
    for i in expected_sources:
        if i in top_k_retrieved:
           count_relevant +=1

    # TODO: Divide by the total expected document count.
    return count_relevant / len(expected_sources) if expected_sources else 0


def reciprocal_rank_at_k(
    retrieved_sources,
    expected_sources,
    k
):
    """
    Calculate the reciprocal rank of the first
    relevant document within the top K results.

    Returns:
        1 / rank of the first relevant document,
        or 0 if no relevant document is retrieved.
    """

    top_k_retrieved = retrieved_sources[:k]
    # TODO: Iterate through the top K retrieved sources.
    for rank, source in enumerate(top_k_retrieved, start=1):
        if source in expected_sources:
            return 1 / rank

    # TODO: Identify the rank of the first relevant source.
    #       Remember that ranking starts from 1.

    # TODO: Return the reciprocal of its rank.

    # TODO: Return 0 if no relevant document is found.
    return 0

def evaluate_retrieval(
    evaluation_dataset,
    documents,
    document_embeddings,
    model,
    top_k=3
):
    """
    Evaluate retrieval performance across all
    answerable questions in the evaluation dataset.

    Returns:
        Dictionary containing average retrieval metrics.
    """

    # TODO 1: Initialize lists to store individual
    #         metric scores.
    hit_scores = []
    precision_scores = []
    recall_scores = []
    reciprocal_rank_scores = []
    metrics = {}
    skipped_qn = 0
    evaluated_questions = 0
    # TODO 2: Iterate through the evaluation dataset.
    for i in evaluation_dataset:
       
    # TODO 3: Extract the question and expected sources.

        question = i["question"]
        expected_sources = i["expected_sources"]
        if not expected_sources:
            skipped_qn += 1
            continue

        evaluated_questions += 1
    # TODO 4: Skip questions with no expected sources.

    # TODO 5: Generate the question embedding using
    #         generate_embeddings() from rag.py.
        question_embedding = generate_embeddings([question],model)[0]

    # TODO 6: Retrieve relevant documents using
    #         retrieve_documents() from rag.py.
        
        retrieved_docs = retrieve_documents(question_embedding,document_embeddings, documents, top_k)

    # TODO 7: Extract the retrieved source names
    #         while preserving their ranking order.
        retrieved_docs = [doc["source"] for doc in retrieved_docs]

    # TODO 8: Calculate all four retrieval metrics.
        hit_scores.append(hit_at_k(retrieved_docs, expected_sources, top_k))
        precision_scores.append(precision_at_k(retrieved_docs, expected_sources, top_k))
        recall_scores.append(recall_at_k(retrieved_docs, expected_sources, top_k))
        reciprocal_rank_scores.append(reciprocal_rank_at_k(retrieved_docs, expected_sources, top_k))
    
    # TODO 9: Store the metric scores.

    # TODO 10: Calculate the average of each metric.
    if evaluated_questions == 0:
        raise ValueError("No answerable questions available for evaluation.")
    hit_rate = np.average(hit_scores)
    precision = np.average(precision_scores)
    recall = np.average(recall_scores)
    mrr = np.average(reciprocal_rank_scores)

    # TODO 11: Return the final evaluation results.
    metrics["total_questions"]= evaluated_questions + skipped_qn
    metrics["evaluated_questions"]= evaluated_questions
    metrics["skipped_questions"]= skipped_qn
    metrics["top_k"]= top_k
    metrics["hit_rate"]= hit_rate
    metrics["precision"]= precision
    metrics["recall"]= recall
    metrics["mrr"]= mrr
    return metrics



def main():
    """
    Execute the retrieval evaluation pipeline.
    """

    # TODO 1: Initialize the embedding model.
    #         Model: all-MiniLM-L6-v2
    model = SentenceTransformer("all-MiniLM-L6-v2")
    # TODO 2: Load documents from the data directory.
    DATA_DIR = Path(__file__).parent / "data"
    
    documents = load_documents(DATA_DIR)
    # TODO 3: Generate document embeddings.
    document_embeddings = generate_embeddings(
            [doc["content"] for doc in documents], model
        )
    # TODO 4: Load evaluation/evaluation_dataset.json.
    EVALUATION_FILE = Path(__file__).parent / "evaluation" / "evaluation_dataset.json"
    evaluation_dataset = load_evaluation_dataset(EVALUATION_FILE)
    print("Evaluation Dataset:", evaluation_dataset)
   

    # TODO 5: Evaluate retrieval with top_k=3.
    result = evaluate_retrieval(evaluation_dataset, documents, document_embeddings,model, 3)

    # TODO 6: Display the evaluation results.
    print("Evaluation result for 3",result)
    # TODO 7: Repeat evaluation with different K values
    #         such as 1, 2, 3 and 5.
    for i in [1,2,3,5]:
        result = evaluate_retrieval(evaluation_dataset, documents, document_embeddings,model, i)
        print(f"Evaluation result for {i}", result)
    




if __name__ == "__main__":
    main()