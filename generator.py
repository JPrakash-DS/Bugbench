import json
import random

# Each task: possible names, correct code, and possible bugs.
# A bug is (line number, correct text, buggy text).
TASKS = [
    {
        "names": ["total", "add_up", "sum_list"],
        "code": [
            "def NAME(numbers):",
            "    result = 0",
            "    for n in numbers:",
            "        result += n",
            "    return result",
        ],
        "bugs": [
            (2, "= 0", "= 1"),
            (3, "in numbers", "in numbers[1:]"),
            (3, "in numbers", "in numbers[:-1]"),
            (4, "+=", "="),
        ],
    },
    {
        "names": ["biggest", "find_max", "largest"],
        "code": [
            "def NAME(numbers):",
            "    best = numbers[0]",
            "    for n in numbers:",
            "        if n > best:",
            "            best = n",
            "    return best",
        ],
        "bugs": [
            (2, "numbers[0]", "0"),
            (4, ">", "<"),
            (5, "= n", "= numbers[0]"),
            (6, "return best", "return n"),
        ],
    },
    {
        "names": ["count_even", "how_many_even", "even_total"],
        "code": [
            "def NAME(numbers):",
            "    count = 0",
            "    for n in numbers:",
            "        if n % 2 == 0:",
            "            count += 1",
            "    return count",
        ],
        "bugs": [
            (2, "= 0", "= 1"),
            (4, "== 0", "== 1"),
            (5, "+= 1", "= 1"),
            (6, "return count", "return count - 1"),
        ],
    },
    {
        "names": ["reverse", "flip_word", "backwards"],
        "code": [
            "def NAME(word):",
            '    result = ""',
            "    for letter in word:",
            "        result = letter + result",
            "    return result",
        ],
        "bugs": [
            (3, "in word", "in word[1:]"),
            (4, "letter + result", "result + letter"),
            (4, "letter + result", "letter"),
            (5, "return result", "return word"),
        ],
    },
]


def make_question(rng):
    """Pick a task and hide exactly one bug in it."""
    task = rng.choice(TASKS)
    lines = list(task["code"])
    lines[0] = lines[0].replace("NAME", rng.choice(task["names"]))
    line_no, good, bad = rng.choice(task["bugs"])
    lines[line_no - 1] = lines[line_no - 1].replace(good, bad)
    return {"code": "\n".join(lines), "bug_line": line_no}


if __name__ == "__main__":
    rng = random.Random()
    questions = [make_question(rng) for _ in range(50)]
    with open("questions.json", "w") as f:
        json.dump(questions, f, indent=2)
    print(questions[0]["code"])
    print("Bug is on line", questions[0]["bug_line"])
    print("Saved 50 questions to questions.json")
