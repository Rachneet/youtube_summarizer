from langchain_core.output_parsers import StrOutputParser 

from src.prompts import create_summary_prompt, create_qa_prompt_template
from src.process import get_transcript, process, chunk_transcript
from src.vectorize import create_faiss_index, retrieve
from src.llm import get_llm, get_embedding_model

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_chain(llm, prompt):
    """
    Create an LLMChain for generating summaries.
    
    :param llm: Language model instance
    :param prompt: PromptTemplate instance
    :param verbose: Boolean to enable verbose output (default: True)
    :return: LLMChain instance
    """
    chain = prompt | llm | StrOutputParser()
    return chain


def generate_answer(question, faiss_index, qa_chain, k=7):
    """
    Retrieve relevant context and generate an answer based on user input.

    Args:
        question: str
            The user's question.
        faiss_index: FAISS
            The FAISS index containing the embedded documents.
        qa_chain: LLMChain
            The question-answering chain (LLMChain) to use for generating answers.
        k: int, optional (default=3)
            The number of relevant documents to retrieve.

    Returns:
        str: The generated answer to the user's question.
    """

    # Retrieve relevant context
    relevant_context = retrieve(question, faiss_index, k=k)

    # Generate answer using the QA chain
    answer = qa_chain.invoke(
        {"context": relevant_context, "question": question}
    )

    return answer


# Initialize an empty string to store the processed transcript after fetching and preprocessing
processed_transcript = ""

def summarize_video(video_url):
    """
    Title: Summarize Video

    Description:
    This function generates a summary of the video using the preprocessed transcript.
    If the transcript hasn't been fetched yet, it fetches it first.

    Args:
        video_url (str): The URL of the YouTube video from which the transcript is to be fetched.

    Returns:
        str: The generated summary of the video or a message indicating that no transcript is available.
    """
    global fetched_transcript, processed_transcript
    
    
    if video_url:
        # Fetch and preprocess transcript
        fetched_transcript = get_transcript(video_url)
        processed_transcript = process(fetched_transcript)
        transcript_len = len(processed_transcript)
        logger.info(f"Fetched transcript of length {transcript_len}")
    else:
        return "Please provide a valid YouTube URL."

    if processed_transcript:
        
        try:
            processed_transcript = processed_transcript[:1000]
            # Step 1: Initialize LLM for summarization
            llm = get_llm(
                model_name="meta-llama/Llama-3.2-3B-Instruct"
            )

            # Step 2: Create the summary prompt and chain
            summary_prompt = create_summary_prompt()
            summary_chain = create_chain(llm, summary_prompt)

            # Step 3: Generate the video summary
            summary = summary_chain.invoke({"transcript": processed_transcript})
            return summary
        except Exception as e:
            logger.error(f"Error during summarization: {str(e)}. \
                         Maybe transcript of length {transcript_len} ")
            return f"An error occurred during summarization: {str(e)}"
    else:
        return "No transcript available. Please fetch the transcript first."
    

def answer_question(video_url, user_question):
    """
    Title: Answer User's Question

    Description:
    This function retrieves relevant context from the FAISS index based on the user’s query 
    and generates an answer using the preprocessed transcript.
    If the transcript hasn't been fetched yet, it fetches it first.

    Args:
        video_url (str): The URL of the YouTube video from which the transcript is to be fetched.
        user_question (str): The question posed by the user regarding the video.

    Returns:
        str: The answer to the user's question or a message indicating that the transcript 
             has not been fetched.
    """
    global fetched_transcript, processed_transcript

    # Check if the transcript needs to be fetched
    if not processed_transcript:
        if video_url:
            # Fetch and preprocess transcript
            fetched_transcript = get_transcript(video_url)
            processed_transcript = process(fetched_transcript)
        else:
            return "Please provide a valid YouTube URL."

    if processed_transcript and user_question:
        # Step 1: Chunk the transcript (only for Q&A)
        chunks = chunk_transcript(processed_transcript)

        # Step 2: Initialize LLM for Q&A
        llm = get_llm(
            model_name="meta-llama/Llama-3.2-3B-Instruct"
        )

        # Step 3: Create FAISS index for transcript chunks (only needed for Q&A)
        embedding_model = get_embedding_model(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        faiss_index = create_faiss_index(chunks, embedding_model)

        # Step 4: Set up the Q&A prompt and chain
        qa_prompt = create_qa_prompt_template()
        qa_chain = create_chain(llm, qa_prompt)

        # Step 5: Generate the answer using FAISS index
        answer = generate_answer(user_question, faiss_index, qa_chain)
        return answer
    else:
        return "Please provide a valid question and ensure the transcript has been fetched."


if __name__ == "__main__":

    # test summarize video function
    video_url = "https://www.youtube.com/watch?v=z7RBPQL0rZ4a"
    summary = summarize_video(video_url)
    print("Video Summary:", summary)


    # test QA prompt
    # prompt = create_qa_prompt_template()
    # chain = create_chain(llm, prompt)

    # example_context = (
    #     "Text: Welcome to the video. Start: 0\n"
    #     "Text: In this video, we will explore the basics of AI. Start: 5\n"
    #     "Text: AI stands for Artificial Intelligence. Start: 10\n"
    #     "Text: It is a field of computer science that focuses on creating intelligent machines. Start: 15\n"
    #     "Text: Thank you for watching! Start: 20\n"
    # )
    # example_question = "What does AI stand for?"

    # answer = chain.invoke(
    #     {"context": example_context, "question": example_question}
    # )
    # print("Answer:", answer)
