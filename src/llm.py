from langchain_huggingface import (
    HuggingFaceEndpoint, ChatHuggingFace, HuggingFaceEndpointEmbeddings
)
import os
from dotenv import load_dotenv
load_dotenv()


def get_llm(model_name: str) -> ChatHuggingFace:

    """
    Initialize and return a HuggingFace chat model.
    """

    generation_params = {
        "max_new_tokens": 1024,
        "temperature": 0.1,
        "top_k": 50,
        "top_p": 0.95,
    } 

    llm =  HuggingFaceEndpoint(
        model=model_name,
        huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY"),
        task="text-generation",
        **generation_params,
    )

    chat = ChatHuggingFace(
        llm=llm,
        verbose=True,
    )
    return chat


def get_embedding_model(model_name: str) -> HuggingFaceEndpointEmbeddings:

    """
    Initialize and return a HuggingFace embeddings model.
    """

    embedding_model = HuggingFaceEndpointEmbeddings(
        model=model_name,
        task="feature-extraction",
        huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY"),
    )
    return embedding_model


if __name__ == "__main__":
    # model_name = "meta-llama/Llama-3.2-3B-Instruct"  # Example model name, replace with your desired model
    # llm = get_llm(model_name)
    # print(llm.invoke("Hello, how are you?"))  # Example usage

    embedding_model_name = "sentence-transformers/all-MiniLM-L6-v2"  # Example embedding model name
    embedding_model = get_embedding_model(embedding_model_name)
    print(embedding_model.embed_documents(["Hello, how are you?"]))  # Example usage
    