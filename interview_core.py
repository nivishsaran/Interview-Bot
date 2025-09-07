# interview_core.py
import os, json
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from prompts import QUESTION_GENERATOR_PROMPT, TECHNICAL_EVAL_PROMPT, BEHAVIORAL_EVAL_PROMPT

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_questions(role: str, domain: str, mode: str, num_questions: int = 3):
    messages = [
        {"role": "system", "content": "You are an expert interview question generator."},
        {"role": "user", "content": QUESTION_GENERATOR_PROMPT.format(
            role=role, domain=domain, mode=mode, num_questions=num_questions
        )}
    ]
    response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    raw = response.choices[0].message.content.strip()

    # ------------------ Clean the LLM output ------------------
    # Remove code block markers ``` or ```json
    if raw.startswith("```"):
        raw = "\n".join(raw.split("\n")[1:])  # skip first line ```
    if raw.endswith("```"):
        raw = "\n".join(raw.split("\n")[:-1])  # skip last line ```

    # ------------------ Parse JSON ------------------
    try:
        questions = json.loads(raw)
        questions = [{"id": i+1, "text": q.get("text", f"Question {i+1}")}
                     for i, q in enumerate(questions)]
    except json.JSONDecodeError:
        # Fallback: split by lines
        questions = [{"id": i+1, "text": line.strip().lstrip("0123456789. ") or f"Question {i+1}"}
                     for i, line in enumerate(raw.split("\n")) if line.strip()]

    return questions

def evaluate_answer(answer: str, role: str, mode: str):
    from prompts import TECHNICAL_EVAL_PROMPT, BEHAVIORAL_EVAL_PROMPT
    from openai import OpenAI
    import os, json
    from dotenv import load_dotenv

    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    prompt = TECHNICAL_EVAL_PROMPT if mode == "technical" else BEHAVIORAL_EVAL_PROMPT
    messages = [
        {"role": "system", "content": "You are an expert interviewer."},
        {"role": "user", "content": prompt.format(answer=answer, role=role)}
    ]
    response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    raw = response.choices[0].message.content.strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"score": None, "feedback": [raw]}

