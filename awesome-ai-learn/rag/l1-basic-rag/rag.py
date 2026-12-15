from anyio import Path
from dotenv import load_dotenv
import numpy as np
import os
from openai import OpenAI
from sentence_transformers import SentenceTransformer
from pathlib import Path
from google import genai

def load_documents(directory):
    """
    Load all text documents from the given directory.

    Args:
        directory: Path to the documents directory.

    Returns:
        List of dictionaries containing source and content.
    """

    # TODO 1: Initialize an empty list to store documents.
    documents = []

    # TODO 2: Iterate through the files in the directory.
    for filename in os.listdir(directory):

    # TODO 3: Process only .txt files.
        if filename.endswith(".txt"):

    # TODO 4: Read each file using UTF-8 encoding.
            with open(os.path.join(directory, filename), "r", encoding="utf-8") as file:
                content = file.read()
    # TODO 5: Store the filename and content in a dictionary.
                doc = {"source": filename, "content": content}
                documents.append(doc)

    # TODO 6: Return the list of documents.
    return documents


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
    embeddings = model.encode(texts)
    # TODO 2: Return the embeddings as a NumPy array.
    return np.array(embeddings)
    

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
    dot_product = np.dot(vector_a, vector_b)
    # TODO 2: Calculate the magnitude of both vectors.
    magnitude_a = np.linalg.norm(vector_a)
    magnitude_b = np.linalg.norm(vector_b)
    # TODO 3: Handle zero-magnitude vectors.
    if magnitude_a == 0 or magnitude_b == 0:
       return 0.0
    # TODO 4: Calculate and return cosine similarity.
    return dot_product/(magnitude_a * magnitude_b)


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
    if top_k == 0:
        return []
    results = []
    for doc, embedding in zip(documents, document_embeddings):
    # TODO 2: Associate each score with its document.
        score = cosine_similarity(query_embedding, embedding)
        results.append({"source": doc["source"], "content": doc["content"], "score": score})
    # TODO 3: Sort the results by similarity score
    #         in descending order.
    results = sorted(results, key=lambda x: x["score"], reverse=True)
    print(results)
    # TODO 4: Return the top K documents.
    if top_k > len(documents):
        return results
    else:
        return results[:top_k]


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
    documents = "\n".join(
        [f"Source: {doc['source']}\nContent: {doc['content']}" for doc in retrieved_documents]
    )
    # TODO 2: Add instructions to answer using only
    #         the provided context.
    instructions = """
                    You are a helpful support assistant.
                    Answer the question using only the provided context.
                    Do not make up information.
                    If the answer is not available in the context,
                    clearly state that sufficient information is unavailable.
                    """
    # TODO 3: Add instructions for handling unavailable
    #         information.

    # TODO 4: Include the user's question.
    prompt = f"Context:\n{documents}\n\nQuestion: {question}\n\nInstructions: {instructions}\n\nAnswer:"
    # TODO 5: Return the constructed prompt.
    return prompt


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
    # response = client.chat.completions.create(
    #     model=model_name,
    #     messages = [{"role": "user", "content": prompt}])

    response = client.models.generate_content(model = model_name,
             contents=prompt)
    return response.text
    # TODO 2: Extract the answer from the response.
    # answer = response.choices[0].message.content.strip()
    # TODO 3: Return the answer as a string.
    # return answer


def main():
    """
    Integrate all components of the RAG pipeline.
    """

    # TODO 1: Load environment variables.
    load_dotenv()
    os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
    # TODO 2: Initialize the embedding model.
    #         Model: all-MiniLM-L6-v2
    model = SentenceTransformer("all-MiniLM-L6-v2")
    # TODO 3: Initialize the OpenAI client.
    client = OpenAI()
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key = gemini_api_key)
    
    # TODO 4: Load documents from the data directory.
    DATA_DIR = Path(__file__).parent / "data"

    documents = load_documents(DATA_DIR)
    # TODO 5: Extract document contents and generate
    #         document embeddings.
    
    document_embeddings = generate_embeddings(
        [doc["content"] for doc in documents], model
    )
    # TODO 6: Accept a question from the user.
    print("Please enter your question:")
    user_question = input()

    # TODO 7: Generate the question embedding.
    query_embedding = generate_embeddings([user_question],model)[0]
    # TODO 8: Retrieve the top 3 relevant documents.
    retrieved_docs = retrieve_documents(
    query_embedding,
    document_embeddings,
    documents,
    top_k=3
)
    # TODO 9: Construct the prompt.
    prompt = build_prompt(user_question, retrieved_docs)
    # TODO 10: Generate the answer.
    answer = generate_answer(prompt, client, "gemini-3.5-flash-lite")

    # TODO 11: Display the generated answer.
    print("\nGenerated Answer:", answer)
if __name__ == "__main__":
    main()
    