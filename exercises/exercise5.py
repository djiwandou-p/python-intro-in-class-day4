# Exercise 5: Simple to-do list


def add_task(tasks, title):
    """Add a new task with done=False."""
    task = {"title": title, "done": False}
    tasks.append(task)
    return task


def mark_done(tasks, title):
    """Mark a task as done (case-insensitive).
    Return True if found, otherwise False."""
    search_title = title.lower()

    for task in tasks:
        if task["title"].lower() == search_title:
            task["done"] = True
            return True

    return False


def list_incomplete(tasks):
    """Return a list of tasks that are not done yet."""
    incomplete = []

    for task in tasks:
        if not task["done"]:
            incomplete.append(task)

    return incomplete


def print_incomplete(tasks):
    incomplete = list_incomplete(tasks)

    if not incomplete:
        print("All tasks are done!")
        return

    print("=== Incomplete Tasks ===")
    for number, task in enumerate(incomplete, start=1):
        print(f"{number}. {task['title']}")


if __name__ == "__main__":
    tasks = []

    add_task(tasks, "Belajar list")
    add_task(tasks, "Belajar dictionary")
    add_task(tasks, "Kerjakan contact book")

    print_incomplete(tasks)

    print()
    print("Mark 'belajar list' as done:", mark_done(tasks, "belajar list"))
    print("Mark 'tidur siang' as done :", mark_done(tasks, "tidur siang"))

    print()
    print_incomplete(tasks)