#short quiz, with json reading
import json
from pathlib import Path
FILEPATH = Path(__file__).resolve().parent/"files"/"questions.json"
with open(str(FILEPATH)) as f:
    contents = f.read()

data = json.loads(contents)

for q in data:
    print(q["question_text"])
    for index, alternative in enumerate(q["alternatives"], start=1):
        print(index, " - ", alternative)
    user_choice = int(input("Enter your answer: "))
    q["user_choice"] = user_choice

score = 0

for index, question in enumerate(data, start=1):
    if question["user_choice"] == question["correct_answer"]:
        score += 1
        result = "Correct Answer"
    else:
        result = "Wrong Answer"
    message = f"{index} - {result} - Your answer is {question['user_choice']}, Correct answer is {question['correct_answer']} "
    print(message)

print(score, "/", len(data))