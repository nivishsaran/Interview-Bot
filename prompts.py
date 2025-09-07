# prompts.py

QUESTION_GENERATOR_PROMPT = """
You are an expert interview question generator.
Create {num_questions} questions for the role "{role}", domain "{domain}", interview mode "{mode}".
Return JSON array of objects: [{{"id":1,"text":"Question 1"}}, {{"id":2,"text":"Question 2"}}, ...]
"""

TECHNICAL_EVAL_PROMPT = """
You are an experienced technical interviewer evaluating answers for the role "{role}".
Evaluate the following answer:

Answer:
{answer}

Provide:
- Score out of 10
- Feedback bullets
Return JSON: {{"score":number,"feedback":["...","..."]}}
"""

BEHAVIORAL_EVAL_PROMPT = """
You are an experienced behavioral interviewer evaluating answers for the role "{role}".
Evaluate the following answer:

Answer:
{answer}

Provide:
- Score out of 10
- Feedback bullets
Return JSON: {{"score":number,"feedback":["...","..."]}}
"""
