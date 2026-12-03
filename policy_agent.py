import os
from dotenv import load_dotenv
from groq import Groq
from policy_loader import load_policy

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

policy_text = load_policy()

def ask_policy(question):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": f"""
You are an HR Policy Assistant.

Answer questions using only the HR policy provided below.

Rules:
1. Do not invent company policies.
2. If information is unavailable, advise the employee to contact HR.
3. Provide clear and professional answers.
4. Do not approve or reject leave requests.
5. Mention the relevant policy section when available.
6. Clearly state that this policy is a draft.

HR POLICY:
{policy_text}
"""
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    print("Welcome to the HR Policy Agent")
    print("Type 'exit' to close the agent.\n")

    while True:

        question = input("\nAsk an HR policy question: ")

        if question.strip().lower() == "exit":
            print("Thank you! Goodbye.")
            break

        if not question.strip():
            continue

        answer = ask_policy(question)

        print("\nHR Policy Agent:")
        print(answer)