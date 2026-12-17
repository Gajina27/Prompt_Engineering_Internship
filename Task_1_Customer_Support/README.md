# Customer Support Reply Generator

## Project Overview
This project is an AI-powered Customer Support Reply Generator developed using Python and the Groq API. It generates customer support replies based on the complaint and selected tone.

## Features
- Accepts customer complaints from users.
- Supports three reply tones: Formal, Friendly, and Apologetic.
- Uses Groq AI to generate customer support replies.
- Compares three prompt engineering variations:
  - Basic Prompt
  - Detailed Prompt
  - Structured Prompt
- Recommends human review for sensitive complaints.
- Saves prompts, AI responses, and review status in a conversation log.
- Includes instructions to avoid unverified promises and invented contact details.

## Technologies Used
- Python
- Groq API
- Python-dotenv

## Project Structure
- `customer_support.py` – Main Python application.
- `conversation_log.txt` – Stores prompts and generated responses.
- `.env.example` – Example environment configuration.
- `requirements.txt` – Required Python packages.

## Setup Instructions

1. Install Python.
2. Install the required packages:

   `pip install -r requirements.txt`

3. Create a `.env` file in the project root.
4. Add your Groq API key:

   `GROQ_API_KEY=your_api_key_here`

5. Run the application:

   `python Task_1_Customer_Support/customer_support.py`

## Output
The application generates three AI responses using different prompt variations and displays the human review status. All generated responses are saved in the conversation log.

## Conclusion
This project demonstrates the practical application of prompt engineering, AI integration, prompt comparison, and automated customer support response generation.