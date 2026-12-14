import numpy as np


def load_documents(directory):
    """
    Load all text documents from the given directory.

    Args:
        directory: Path to the documents directory.

    Returns:
        List of dictionaries containing source and content.
    """

    # TODO 1: Initialize an empty list to store documents.

    # TODO 2: Iterate through the files in the directory.

    # TODO 3: Process only .txt files.

    # TODO 4: Read each file using UTF-8 encoding.

    # TODO 5: Store the filename and content in a dictionary.

    # TODO 6: Return the list of documents.

    raise NotImplementedError("Implement load_documents")


def generate_embeddings(texts, model):
    """
    Generate embeddings for a list of text strings.

    Args:
        texts: List of strings.
        model: Sentence Transformer model.

    Returns:
        Two-dimensional NumPy array of embeddings.
    """

    # TODO 1: Use the provided model to generate embeddings.

    # TODO 2: Return the embeddings as a NumPy array.

    raise NotImplementedError("Implement generate_embeddings")


def cosine_similarity(vector_a, vector_b):
    """
    Calculate cosine similarity between two vectors.

    Args:
        vector_a: First numerical vector.
        vector_b: Second numerical vector.

    Returns:
        Similarity score as a float.
    """

    # TODO 1: Calculate the dot product.

    # TODO 2: Calculate the magnitude of both vectors.

    # TODO 3: Handle zero-magnitude vectors.

    # TODO 4: Calculate and return cosine similarity.

    raise NotImplementedError("Implement cosine_similarity")


def retrieve_documents(
    query_embedding,
    document_embeddings,
    documents,
    top_k=3
):
    """
    Retrieve the most relevant documents for a query.

    Args:
        query_embedding: Embedding of the user question.
        document_embeddings: Embeddings of all documents.
        documents: List of document dictionaries.
        top_k: Number of documents to retrieve.

    Returns:
        List of dictionaries containing source,
        content and similarity score.
    """

    # TODO 1: Calculate similarity between the query
    #         and each document embedding.

    # TODO 2: Associate each score with its document.

    # TODO 3: Sort the results by similarity score
    #         in descending order.

    # TODO 4: Return the top K documents.

    raise NotImplementedError("Implement retrieve_documents")


def build_prompt(question, retrieved_documents):
    """
    Construct a prompt using the retrieved documents.

    Args:
        question: User question.
        retrieved_documents: List of relevant documents.

    Returns:
        Formatted prompt as a string.
    """

    # TODO 1: Combine the retrieved document contents
    #         along with their source names.

    # TODO 2: Add instructions to answer using only
    #         the provided context.

    # TODO 3: Add instructions for handling unavailable
    #         information.

    # TODO 4: Include the user's question.

    # TODO 5: Return the constructed prompt.

    raise NotImplementedError("Implement build_prompt")


def generate_answer(prompt, client, model_name):
    """
    Generate an answer using a Large Language Model.

    Args:
        prompt: Constructed prompt.
        client: OpenAI client.
        model_name: Generation model name.

    Returns:
        Generated answer as a string.
    """

    # TODO 1: Send the prompt to the generation model.

    # TODO 2: Extract the answer from the response.

    # TODO 3: Return the answer as a string.

    raise NotImplementedError("Implement generate_answer")


def main():
    """
    Integrate all components of the RAG pipeline.
    """

    # TODO 1: Load environment variables.

    # TODO 2: Initialize the embedding model.
    #         Model: all-MiniLM-L6-v2

    # TODO 3: Initialize the OpenAI client.

    # TODO 4: Load documents from the data directory.

    # TODO 5: Extract document contents and generate
    #         document embeddings.

    # TODO 6: Accept a question from the user.

    # TODO 7: Generate the question embedding.

    # TODO 8: Retrieve the top 3 relevant documents.

    # TODO 9: Construct the prompt.

    # TODO 10: Generate the answer.

    # TODO 11: Display the generated answer.

    raise NotImplementedError("Implement main")


if __name__ == "__main__":
    main()