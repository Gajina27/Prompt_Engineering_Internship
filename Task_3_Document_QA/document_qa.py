
import os
import json
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


def load_document(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def split_into_chunks(text, chunk_size=500):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks


def retrieve_relevant_chunks(question, chunks):
    keywords = question.lower().split()
    relevant_chunks = []

    for chunk in chunks:
        chunk_lower = chunk.lower()

        if any(keyword in chunk_lower for keyword in keywords):
            relevant_chunks.append(chunk)

    return relevant_chunks


def ask_groq(question, relevant_chunks):
    if not relevant_chunks:
        return "Not found in document."

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
    Answer the question using ONLY the document content below.

    If the answer is not available in the document,
    reply exactly: Not found in document.

    Document content:
    {context}

    Question:
    {question}
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content


def save_log(question, answer, source_chunks):
    with open(
        "Task_3_Document_QA/qa_log.txt",
        "a",
        encoding="utf-8"
    ) as file:
        file.write("\n-----------------------------\n")
        file.write(f"Date: {datetime.now()}\n")
        file.write(f"Question: {question}\n")
        file.write(f"Answer: {answer}\n")
        file.write(f"Source Chunks: {source_chunks}\n")


def main():
    file_path = "Task_3_Document_QA/documents/sample_document.txt"

    try:
        document = load_document(file_path)

        if not document.strip():
            print("Document is empty.")
            return

        chunks = split_into_chunks(document)

        print("Document loaded successfully!")
        print("Total chunks:", len(chunks))

        while True:
            question = input(
                "\nAsk a question (or type exit): "
            ).strip()

            if question.lower() == "exit":
                print("Exiting Document Q&A.")
                break

            if not question:
                print("Please enter a question.")
                continue

            relevant_chunks = retrieve_relevant_chunks(
                question, chunks
            )

            answer = ask_groq(question, relevant_chunks)

            print("\nAnswer:")
            print(answer)

            print("\nSource Chunks:")
            if relevant_chunks:
                for chunk in relevant_chunks:
                    print(chunk)
            else:
                print("No relevant source chunk found.")

            save_log(question, answer, relevant_chunks)

    except FileNotFoundError:
        print("Error: Document file not found.")

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
