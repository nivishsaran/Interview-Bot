import openai
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Create a client object (new API style)
client = openai.OpenAI()

def ask_interview_question(role="Software Engineer", domain="Backend"):
    prompt = f"""
You are a technical interviewer for a {role} position in the {domain} domain.
Ask one technical interview question suitable for a mid-level candidate.
Then wait for the user's answer.
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    question = response.choices[0].message.content
    return question

def evaluate_answer(user_answer, role="Software Engineer", domain="Backend"):
    eval_prompt = f"""
You are evaluating a candidate's answer to a technical interview question for a {role} ({domain}) role.
Here is the candidate's answer:
\"\"\"{user_answer}\"\"\"

Evaluate the answer based on:
- Clarity
- Technical accuracy
- Completeness
- Real-world applicability

Provide constructive feedback and a score out of 10.
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": eval_prompt}],
        temperature=0.7
    )
    feedback = response.choices[0].message.content
    return feedback

# Run the interview
if __name__ == "__main__":
    print("🤖 Interview Bot: Technical Round\n")
    question = ask_interview_question()
    print("Question:", question)

    user_answer = input("\nYour Answer: ")
    feedback = evaluate_answer(user_answer)
    print("\n📝 Feedback:\n", feedback)