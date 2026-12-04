from database import SessionLocal
from repositories.task import TaskRepository

with SessionLocal() as session:
    task_repo = TaskRepository(session)

    # 1
    tasks = task_repo.get_completed()
    print(f"Задачи по статусу выполнения")
    for task in tasks:
        print(task)

    # 2
    priority = ("low")
    tasks_priority = task_repo.get_by_priority(priority)
    print(f"Задачи по приоритету: {priority} ")
    for task in tasks_priority:
        print(task)

