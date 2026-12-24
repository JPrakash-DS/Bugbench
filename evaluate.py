import json
import re
import sys
from pathlib import Path


def make_quiz(count=20):
    questions = json.loads(Path("questions.json").read_text())[:count]
    text = [
        "Each Python function below has exactly one bug.",
        "Find the line number with the bug. Line 1 is the 'def' line.",
        "Reply only with one answer per line, like 1:3 (question 1, line 3).",
        "",
    ]
    for number, q in enumerate(questions, 1):
        text.append(f"Question {number}")
        for line_no, line in enumerate(q["code"].split("\n"), 1):
            text.append(f"{line_no}  {line}")
        text.append("")
    Path("quiz.txt").write_text("\n".join(text))
    Path("answer_key.json").write_text(json.dumps([q["bug_line"] for q in questions]))
    Path("answers").mkdir(exist_ok=True)
    print(f"Made quiz.txt with {len(questions)} questions")


def score():
    key = json.loads(Path("answer_key.json").read_text())
    files = sorted(Path("answers").glob("*.txt"))
    if not files:
        print("No answer files found in the answers folder")
    for file in files:
        reply = file.read_text(encoding="utf-8-sig", errors="ignore")
        pairs = re.findall(r"(\d+)\s*:\s*(\d+)", reply)
        given = {int(q): int(line) for q, line in pairs}
        right = sum(given.get(i) == line for i, line in enumerate(key, 1))
        print(f"{file.stem}: {right}/{len(key)} = {100 * right / len(key):.0f}%")


if __name__ == "__main__":
    if sys.argv[1:] == ["make"]:
        make_quiz()
    else:
        score()