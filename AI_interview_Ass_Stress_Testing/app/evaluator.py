import random

def evaluate_answer(answer):
    if not answer.strip():
        return {"score": 0}
    elif "python" in answer.lower():
        return {"score": 8}
    else:
        return {"score": random.randint(3, 7)}