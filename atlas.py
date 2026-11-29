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
        return [task for task in tasks if not task["done"]]
    raise ValueError("Unknown mode")


def titles(tasks):
    return [task["title"] for task in tasks]


assert titles(select_tasks(TASKS)) == ["Write plan", "Ask reviewer"]
print("PASS: default unfinished")
assert select_tasks([]) == []
print("PASS: empty input")


assert titles(select_tasks(TASKS, "all")) == [
    "Read brief", "Write plan", "Ask reviewer"
], "all view must retain completed tasks"
print("PASS: explicit all")
before = [task.copy() for task in TASKS]
select_tasks(TASKS)
assert TASKS == before, "selection must preserve stored records"
print("PASS: input preserved")
print("REVIEW FOLLOW-UP: 4 checks passed")
