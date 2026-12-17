# Task 3 – Document Q&A System

## Overview
A Python-based Document Question Answering system that uses the Groq API to answer questions based only on the content of a supplied document.

## Features
- Loads text documents.
- Splits documents into smaller chunks.
- Retrieves relevant chunks using keyword matching.
- Uses Groq AI to generate answers from retrieved content.
- Returns "Not found in document" when relevant information is unavailable.
- Displays source chunks used for answering.
- Logs questions, answers, and source chunks.

## Technologies Used
- Python
- Groq API
- python-dotenv

## Project Structure
```text
Task_3_Document_QA/
│
├── document_qa.py
├── README.md
├── qa_log.txt
└── documents/
    └── sample_document.txt
```

## How to Run
From the main project folder, execute:

```bash
python Task_3_Document_QA/document_qa.py
```

Enter your questions when prompted.

Type `exit` to stop the program.

## Configuration
Store your Groq API key in the root `.env` file:

```text
GROQ_API_KEY=your_api_key
```

## Output
The system displays the AI-generated answer and the source document chunks used to answer the question.

If the information is unavailable, it returns:

`Not found in document.`

## Note
This project is developed for educational purposes as part of the Prompt Engineering Internship at Mavrista Technologies.