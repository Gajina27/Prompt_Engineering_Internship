# Task 2 – Resume Screener

## Overview
A Python-based AI Resume Screener that uses the Groq API to extract candidate information, evaluate resumes, and process multiple resumes in batches.

## Features
- Extracts candidate name, skills, experience, and education.
- Returns extracted information in JSON format.
- Calculates resume scores based on required job skills.
- Supports batch processing of multiple resume files.
- Displays a summary table with candidate names, experience, and scores.
- Uses Groq AI for resume information extraction.

## Technologies Used
- Python
- Groq API
- JSON
- python-dotenv

## Project Structure
```text
Task_2_Resume_Screener/
│
├── resume_screener.py
├── README.md
└── resumes/
    ├── resume1.txt
    └── resume2.txt
```

## How to Run
From the main project folder, execute:

```bash
python Task_2_Resume_Screener/resume_screener.py
```

Enter the resume details and follow the prompts.

To process multiple resumes, enter `yes` when asked.

## Configuration
Store the Groq API key in the root `.env` file:

```text
GROQ_API_KEY=your_api_key
```

## Output
The application displays extracted resume information in JSON format and provides a resume scoring summary for multiple candidates.

## Note
This project is developed for educational purposes as part of the Prompt Engineering Internship at Mavrista Technologies.