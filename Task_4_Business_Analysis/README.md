# Task 4 – Multi-Step Reasoning Assistant

## Overview
This project is a Multi-Step Reasoning Assistant developed using Python and the Groq API. It analyzes business scenarios using two different prompting methods: Direct Prompting and Structured Step-by-Step Prompting.

## Features
- Analyzes multiple business scenarios.
- Generates direct business analysis.
- Generates structured step-by-step analysis.
- Identifies business problems and possible solutions.
- Provides hypotheses, required data, and recommended next steps.
- Compares responses from two prompting methods.
- Saves prompts and AI-generated responses in a log file.

## Technologies Used
- Python
- Groq API
- python-dotenv

## Prompting Methods

### 1. Direct Prompting
Generates a clear recommendation by identifying the main problem, possible solution, and expected outcome.

### 2. Structured Prompting
Analyzes the scenario systematically using:
- Problem Identification
- Hypotheses
- Data Required
- Possible Solutions
- Recommended Next Steps

## Business Scenarios
1. A small shop experiencing a decrease in sales.
2. A company receiving customer complaints about delayed deliveries.
3. A startup struggling to attract new customers.

## Project Structure
```text
Task_4_Business_Analysis/
│
├── business_analysis.py
├── analysis_log.txt
└── README.md
```

## How to Run

1. Install the required packages:

```bash
pip install groq python-dotenv
```

2. Configure your Groq API key in the project's root `.env` file.

3. Run the program from the project root:

```bash
python Task_4_Business_Analysis/business_analysis.py
```

## Output
The assistant generates direct and structured analyses for all three business scenarios. The prompts and generated responses are saved in `analysis_log.txt`.

## Conclusion
This project demonstrates how different prompting techniques can improve the structure and clarity of AI-generated business analysis.