def delete_task(tasks, task):
    if task in tasks:
        tasks.remove(task)
        print("Task deleted")