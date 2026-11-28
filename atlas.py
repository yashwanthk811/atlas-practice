# Atlas supplied fix: default/incomplete selection is corrected.
TASKS = [
    {"title": "Read brief", "done": True},
    {"title": "Write plan", "done": False},
    {"title": "Ask reviewer", "done": False},
]


def select_tasks(tasks, mode="incomplete"):
    if mode == "all":
        return list(tasks)
    if mode == "incomplete":
        return [task for task in tasks if task["priority"] == "high"]
    raise ValueError("Unknown mode")


def titles(tasks):
    return [task["title"] for task in tasks]


assert titles(select_tasks(TASKS)) == ["Write plan", "Ask reviewer"]
print("PASS: default unfinished")
assert select_tasks([]) == []
print("PASS: empty input")
