import json
import random


def make_question(rng):
    """Build a tiny function that has exactly one hidden bug."""
    name = rng.choice(["total", "add_up", "sum_list"])
    var = rng.choice(["result", "acc", "s"])
    lines = [
        f"def {name}(numbers):",
        f"    {var} = 0",
        "    for i in range(len(numbers)):",
        f"        {var} += numbers[i]",
        f"    return {var}",
    ]
    # (line number, correct text, buggy text)
    bugs = [
        (2, "= 0", "= 1"),
        (3, "range(len(numbers))", "range(1, len(numbers))"),
        (3, "range(len(numbers))", "range(len(numbers) - 1)"),
        (4, "+=", "="),
    ]
    line_no, good, bad = rng.choice(bugs)
    lines[line_no - 1] = lines[line_no - 1].replace(good, bad)
    return {"code": "\n".join(lines), "bug_line": line_no}


if __name__ == "__main__":
    rng = random.Random()
    questions = [make_question(rng) for _ in range(10)]
    with open("questions.json", "w") as f:
        json.dump(questions, f, indent=2)
    print(questions[0]["code"])
    print("Bug is on line", questions[0]["bug_line"])
    print("Saved 10 questions to questions.json")