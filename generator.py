import json
import random

# (possible names, correct code, possible bugs)
# A bug is (line number, correct text, buggy text).
TASKS = [
    (
        ["search", "find_index", "locate"],
        """def NAME(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1""",
        [(3, "len(items) - 1", "len(items) - 2"), (4, "<=", "<"),
         (9, "mid + 1", "mid + 2"), (11, "mid - 1", "mid - 2")],
    ),
    (
        ["merge", "combine", "join_sorted"],
        """def NAME(a, b):
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])
    out.extend(b[j:])
    return out""",
        [(4, "j < len(b)", "j < len(b) - 1"), (5, "<=", ">="),
         (11, "a[i:]", "a[i + 1:]"), (12, "b[j:]", "b[j + 1:]")],
    ),
    (
        ["best_sum", "max_run", "top_window"],
        """def NAME(numbers):
    best = numbers[0]
    current = numbers[0]
    for n in numbers[1:]:
        current = max(n, current + n)
        best = max(best, current)
    return best""",
        [(2, "numbers[0]", "0"), (3, "numbers[0]", "0"),
         (4, "numbers[1:]", "numbers"), (5, "max(n, current + n)", "max(0, current + n)")],
    ),
    (
        ["encode", "compress", "pack"],
        """def NAME(text):
    result = []
    count = 1
    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            result.append((text[i - 1], count))
            count = 1
    if text:
        result.append((text[-1], count))
    return result""",
        [(3, "= 1", "= 0"), (4, "range(1, len(text))", "range(1, len(text) - 1)"),
         (8, "text[i - 1]", "text[i]"), (9, "= 1", "= 0")],
    ),
    (
        ["is_balanced", "check_brackets", "valid_pairs"],
        """def NAME(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack""",
        [(8, "not stack or", "stack and"), (8, "stack.pop()", "stack[-1]"),
         (9, "False", "True"), (10, "not stack", "True")],
    ),
    (
        ["second_largest", "runner_up", "next_best"],
        """def NAME(numbers):
    first = second = float("-inf")
    for n in numbers:
        if n > first:
            second = first
            first = n
        elif first > n > second:
            second = n
    return second""",
        [(4, "n > first", "n >= first"), (5, "= first", "= n"),
         (7, "first > n > second", "first >= n > second"), (9, "second", "first")],
    ),
]


def build(task, name, bug):
    lines = task[1].split("\n")
    lines[0] = lines[0].replace("NAME", name)
    line_no, good, bad = bug
    lines[line_no - 1] = lines[line_no - 1].replace(good, bad)
    return {"code": "\n".join(lines), "bug_line": line_no}


if __name__ == "__main__":
    rng = random.Random()
    questions = []
    for i in range(60):
        task = TASKS[i % len(TASKS)]
        questions.append(build(task, rng.choice(task[0]), rng.choice(task[2])))
    rng.shuffle(questions)
    with open("questions.json", "w") as f:
        json.dump(questions, f, indent=2)
    print(questions[0]["code"])
    print("Bug is on line", questions[0]["bug_line"])
    print("Saved 60 questions to questions.json")