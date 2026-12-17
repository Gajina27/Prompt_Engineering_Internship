
import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


def extract_resume_details(resume_text):
    prompt = f"""
    You are a professional resume screening assistant.

    Extract the following details from the resume:
    1. Candidate name
    2. Skills
    3. Years of experience
    4. Education

    Return only valid JSON in this format:

    {{
        "name": "",
        "skills": [],
        "years_of_experience": "",
        "education": ""
    }}

    Do not invent missing information.
    If information is unavailable, use an empty string or empty list.

    Resume:
    {resume_text}
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content

def calculate_resume_score(skills, required_skills):
    if not required_skills:
        return 0

    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in [s.lower() for s in skills]
    ]

    score = (len(matched_skills) / len(required_skills)) * 100

    return round(score, 2)
def batch_process_resumes(folder_path, required_skills):
    results = []

    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                resume_text = file.read()

            try:
                result = extract_resume_details(resume_text)
                details = json.loads(result)

                score = calculate_resume_score(
                    details.get("skills", []),
                    required_skills
                )

                results.append({
                    "Name": details.get("name", "Unknown"),
                    "Experience": details.get("years_of_experience", ""),
                    "Score": score
                })

            except Exception as error:
                print(f"Error processing {filename}: {error}")

    print("\nBatch Resume Screening Summary")
    print("-" * 55)
    print(f"{'Name':<20}{'Experience':<20}{'Score':<10}")
    print("-" * 55)

    for item in results:
        print(
            f"{item['Name']:<20}"
            f"{item['Experience']:<20}"
            f"{item['Score']}%"
        )

    print("-" * 55)
    print(f"Total resumes processed: {len(results)}")
def main():
    print("Enter resume details.")
    print("Type END on a new line to finish:\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    resume_text = "\n".join(lines).strip()

    if not resume_text:
        print("Error: Resume text cannot be empty.")
        return

    try:
        result = extract_resume_details(resume_text)

        details = json.loads(result)
        required_skills = input(
            "\nEnter required skills separated by commas: "
        ).split(",")

        required_skills = [skill.strip() for skill in required_skills]

        score = calculate_resume_score(
            details.get("skills", []),
            required_skills
        )

        print("\nResume Score:", score, "%")

        print("\nExtracted Resume Details:")
        print(json.dumps(details, indent=4))
        process_batch = input(
            "\nDo you want to process all resumes? (yes/no): "
        ).strip().lower()

        if process_batch == "yes":
            batch_skills = input(
                "Enter required skills separated by commas: "
            ).split(",")

            batch_skills = [
                skill.strip() for skill in batch_skills
            ]

            batch_process_resumes(
                "Task_2_Resume_Screener/resumes",
                batch_skills
            )

    except json.JSONDecodeError:
        print("Error: AI returned an invalid JSON response.")
        print(result)

    except Exception as error:
        print("Groq API Error:", error)


if __name__ == "__main__":
    main()
