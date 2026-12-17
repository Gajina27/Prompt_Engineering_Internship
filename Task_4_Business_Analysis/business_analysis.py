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


def analyze_business(scenario, method):
    if method == "direct":
        prompt = f"""
        Analyze this business scenario and provide a clear recommendation.

        Scenario:
        {scenario}

        Include:
        1. Main problem
        2. Possible solution
        3. Expected outcome
        """

    else:
        prompt = f"""
        You are a business analysis assistant.

        Analyze the following scenario systematically.

        Scenario:
        {scenario}

        Structure your response into:
        1. Problem identification
        2. Hypotheses
        3. Data required
        4. Possible solutions
        5. Recommended next steps

        Do not invent facts or data.
        Clearly mention assumptions.
        """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return prompt, response.choices[0].message.content


def save_log(scenario, direct_result, structured_result):
    with open(
        "Task_4_Business_Analysis/analysis_log.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write("\n================================\n")
        file.write(f"Date: {datetime.now()}\n")
        file.write(f"Scenario: {scenario}\n")

        file.write("\nDirect Prompt:\n")
        file.write(direct_result[0])

        file.write("\nDirect Response:\n")
        file.write(direct_result[1])

        file.write("\nStructured Prompt:\n")
        file.write(structured_result[0])

        file.write("\nStructured Response:\n")
        file.write(structured_result[1])


def main():
    print("Business Analysis Assistant")
    print("-" * 35)

    scenarios = [
        "A small shop is experiencing a decrease in sales.",
        "A company is receiving customer complaints about delayed deliveries.",
        "A startup is struggling to attract new customers."
    ]

    for index, scenario in enumerate(scenarios, start=1):
        print(f"\nScenario {index}: {scenario}")

        try:
            print("\nGenerating direct analysis...")
            direct_result = analyze_business(scenario, "direct")
            print("\nDirect Analysis:\n")
            print(direct_result[1])

            print("\nGenerating structured analysis...")
            structured_result = analyze_business(
                scenario, "structured"
            )
            print("\nStructured Analysis:\n")
            print(structured_result[1])

            save_log(
                scenario,
                direct_result,
                structured_result
            )

        except Exception as error:
            print("Groq API Error:", error)
            return

    print("\nAll business scenarios analyzed successfully!")
    print("Analysis saved in analysis_log.txt")


if __name__ == "__main__":
    main()