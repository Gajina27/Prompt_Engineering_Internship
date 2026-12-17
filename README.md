# Prompt Engineering Internship

## About the Project

This repository contains four Python-based projects developed as part of my one-month Prompt Engineering Internship at **Mavrista Technologies**.

The projects demonstrate practical applications of Prompt Engineering, Generative AI, and Groq API integration.

## Technologies Used

- Python
- Groq API
- Prompt Engineering
- Python-dotenv
- JSON

## Internship Tasks

### Task 1 – Customer Support Reply Generator

- Generates AI-powered customer support replies using Groq.
- Supports Formal, Friendly, and Apologetic tones.
- Compares three different prompt variations.
- Provides a confidence indicator and human review recommendation.
- Stores prompts and generated responses in a conversation log.

### Task 2 – Resume Screener

- Extracts candidate details from resume text using AI.
- Identifies candidate name, skills, experience, and education.
- Generates structured JSON output.
- Calculates resume scores based on required skills.
- Supports batch processing of multiple resumes.

### Task 3 – Document Q&A System

- Loads and processes text documents.
- Splits documents into smaller chunks.
- Retrieves relevant content based on user questions.
- Generates answers using only the supplied document context.
- Responds with "Not found in document" when relevant information is unavailable.
- Displays source content and logs questions and answers.

### Task 4 – Multi-Step Reasoning Assistant

- Analyzes business scenarios using Groq AI.
- Compares Direct Prompting and Structured Prompting.
- Identifies business problems and hypotheses.
- Suggests required data and possible solutions.
- Provides recommended next steps.
- Saves prompts and AI-generated analysis in a log file.

## Project Structure

```text
Prompt_Engineering_Internship/
│
├── Task_1_Customer_Support/
│   ├── customer_support.py
│   ├── conversation_log.txt
│   └── README.md
│
├── Task_2_Resume_Screener/
│   ├── resume_screener.py
│   ├── resumes/
│   └── README.md
│
├── Task_3_Document_QA/
│   ├── document_qa.py
│   ├── documents/
│   ├── qa_log.txt
│   └── README.md
│
├── Task_4_Business_Analysis/
│   ├── business_analysis.py
│   ├── analysis_log.txt
│   └── README.md
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Gajina27/Prompt_Engineering_Internship.git
```

### 2. Navigate to the Project Directory

```bash
cd Prompt_Engineering_Internship
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_api_key_here
```

Replace the placeholder with your own Groq API key.

**Note:** Never upload your actual `.env` file or API key to GitHub.

## How to Run the Projects

Run each task from the project root directory:

**Task 1:**
```bash
python Task_1_Customer_Support/customer_support.py
```

**Task 2:**
```bash
python Task_2_Resume_Screener/resume_screener.py
```

**Task 3:**
```bash
python Task_3_Document_QA/document_qa.py
```

**Task 4:**
```bash
python Task_4_Business_Analysis/business_analysis.py
```

## Learning Outcomes

- Practical understanding of Prompt Engineering.
- Working with Groq API for AI integration.
- Designing and comparing different prompting techniques.
- Extracting and processing structured information using AI.
- Building document-based question-answering systems.
- Applying AI to practical business scenarios.
- Python programming and project development.

## Acknowledgement

I would like to thank **Mavrista Technologies** for providing this internship opportunity and helping me gain practical experience in Prompt Engineering.

## Author

**Gajina S**

GitHub: [Gajina27](https://github.com/Gajina27)

LinkedIn: [linkedin.com/in/gajina27](https://linkedin.com/in/gajina27)
