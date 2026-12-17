
import os
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"


def generate_reply(prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    return response.choices[0].message.content



def check_human_review(complaint):
    keywords = [
        "refund", "payment", "fraud",
        "cancel", "complaint", "damaged"
    ]

    for word in keywords:
        if word in complaint.lower():
            return "Confidence: Low | Human review recommended"

    return "Confidence: Medium | Human review not critical"



def compare_prompts(complaint, tone):
    prompts = {
        "Variation 1 - Basic":
    f"""
    Write a {tone} customer support reply for this complaint: {complaint}

    Important rules:
    - Never invent phone numbers, email addresses or company details.
    - Never promise refunds, replacements or compensation.
    - Do not assume company policies.
    - Ask for necessary information politely.
    - Keep the response professional and concise.
    """,

        "Variation 2 - Detailed":
    f"""
    You are an experienced customer support agent.
    Write a {tone} reply.
    Acknowledge the customer's issue and provide helpful assistance.

    Rules:
    - Never invent contact details or company information.
    - Never guarantee refunds, replacements or compensation.
    - Do not make promises without confirmation.
    - Ask for relevant details when necessary.
    - Keep the response professional.

    Complaint: {complaint}
    """,

        "Variation 3 - Structured":
    f"""
    Role: Customer Support Agent
    Tone: {tone}

    Tasks:
    1. Acknowledge the customer's complaint.
    2. Express appropriate concern.
    3. Ask for necessary information.
    4. Suggest suitable next steps.

    Rules:
    - Never invent phone numbers or email addresses.
    - Never promise refunds or replacements without confirmation.
    - Do not assume company policies.
    - Use only the information provided.
    - Keep the reply clear and professional.

    Customer Complaint: {complaint}
    """
    }

    return prompts


def save_log(complaint, tone, responses, review):
    with open(
        "Task_1_Customer_Support/conversation_log.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write("\n================================\n")
        file.write(f"Date: {datetime.now()}\n")
        file.write(f"Complaint: {complaint}\n")
        file.write(f"Tone: {tone}\n")

        for name, data in responses.items():
            file.write(f"\n{name}\n")
            file.write(f"Prompt:\n{data['prompt']}\n")
            file.write(f"AI Response:\n{data['response']}\n")

        file.write(f"\nReview Status: {review}\n")


def main():
    complaint = input("Enter customer complaint: ").strip()

    if not complaint:
        print("Error: Complaint cannot be empty.")
        return

    print("\nChoose reply tone:")
    print("1. Formal")
    print("2. Friendly")
    print("3. Apologetic")

    choice = input("Enter your choice (1-3): ").strip()

    tones = {
        "1": "formal",
        "2": "friendly",
        "3": "apologetic"
    }

    if choice not in tones:
        print("Error: Please select a valid tone (1-3).")
        return

    tone = tones[choice]
    prompts = compare_prompts(complaint, tone)
    review = check_human_review(complaint)

    responses = {}

    try:
        for name, prompt in prompts.items():
            print(f"\nGenerating {name}...")

            ai_reply = generate_reply(prompt)

            responses[name] = {
                "prompt": prompt,
                "response": ai_reply
            }

            print(f"\n{name} AI Response:\n")
            print(ai_reply)

    except Exception as error:
        print(f"\nGroq API Error: {error}")
        return

    print("\nReview Status:")
    print(review)

    save_log(complaint, tone, responses, review)

    print("\nAll three AI responses saved successfully!")


if __name__ == "__main__":
    main()
