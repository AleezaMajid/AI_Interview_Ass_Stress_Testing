from evaluator import evaluate_answer

if __name__ == "__main__":
    answer = input("Enter answer: ")
    result = evaluate_answer(answer)
    print(result)