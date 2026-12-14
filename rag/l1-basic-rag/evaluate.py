import json
import numpy as np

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

    # TODO: Read the JSON file and return its contents.

    raise NotImplementedError


def hit_at_k(retrieved_sources, expected_sources, k):
    """
    Check whether at least one relevant document
    exists among the top K retrieved documents.

    Returns:
        1 if a relevant document is found, otherwise 0.
    """

    # TODO: Select the top K retrieved sources.

    # TODO: Check whether any expected source is present.

    # TODO: Return 1 or 0.

    raise NotImplementedError


def precision_at_k(retrieved_sources, expected_sources, k):
    """
    Calculate the proportion of relevant documents
    among the top K retrieval positions.

    Returns:
        Float between 0 and 1.
    """

    # TODO: Select the top K retrieved sources.

    # TODO: Count the relevant documents.

    # TODO: Divide the relevant document count by K.

    raise NotImplementedError


def recall_at_k(retrieved_sources, expected_sources, k):
    """
    Calculate the proportion of expected relevant
    documents retrieved within the top K results.

    Returns:
        Float between 0 and 1.
    """

    # TODO: Select the top K retrieved sources.

    # TODO: Count the relevant documents retrieved.

    # TODO: Divide by the total expected document count.

    raise NotImplementedError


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

    # TODO: Iterate through the top K retrieved sources.

    # TODO: Identify the rank of the first relevant source.
    #       Remember that ranking starts from 1.

    # TODO: Return the reciprocal of its rank.

    # TODO: Return 0 if no relevant document is found.

    raise NotImplementedError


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

    # TODO 2: Iterate through the evaluation dataset.

    # TODO 3: Extract the question and expected sources.

    # TODO 4: Skip questions with no expected sources.

    # TODO 5: Generate the question embedding using
    #         generate_embeddings() from rag.py.

    # TODO 6: Retrieve relevant documents using
    #         retrieve_documents() from rag.py.

    # TODO 7: Extract the retrieved source names
    #         while preserving their ranking order.

    # TODO 8: Calculate all four retrieval metrics.

    # TODO 9: Store the metric scores.

    # TODO 10: Calculate the average of each metric.

    # TODO 11: Return the final evaluation results.

    raise NotImplementedError


def main():
    """
    Execute the retrieval evaluation pipeline.
    """

    # TODO 1: Initialize the embedding model.
    #         Model: all-MiniLM-L6-v2

    # TODO 2: Load documents from the data directory.

    # TODO 3: Generate document embeddings.

    # TODO 4: Load evaluation/evaluation_dataset.json.

    # TODO 5: Evaluate retrieval with top_k=3.

    # TODO 6: Display the evaluation results.

    # TODO 7: Repeat evaluation with different K values
    #         such as 1, 2, 3 and 5.

    raise NotImplementedError


if __name__ == "__main__":
    main()