from database import SessionLocal
from models import Task
from repositories.task import TaskRepository

with SessionLocal() as session:
    task_repo = TaskRepository(session)

    # 1
    tasks = task_repo.get_completed()
    print(f"Задачи по статусу выполнения")
    for task in tasks:
        print(task)

    # 2
    priority = "low"
    tasks_priority = task_repo.get_by_priority(priority)
    print(f"Задачи по приоритету: {priority} ")
    for task in tasks_priority:
        print(task)

    # 3
    search_title = "ОТЧЕТ"
    tasks_search_by_title = task_repo.search_by_title(search_title)
    print(f"Задачи по названию: {search_title}")
    for task in tasks_search_by_title:
        print(task)

    # 4
    user_uncompleted_id = 1
    tasks_user_uncompleted = task_repo.get_user_uncompleted(user_uncompleted_id)
    print(f"Задачи не выполненные по пользователю c id: {user_uncompleted_id}")
    for task in tasks_user_uncompleted:
        print(task)

    # 5
    tasks_id = [1, 3, 11]
    tasks_get_by_id = task_repo.get_by_id(tasks_id)
    print(f"Задачи по нескольким id: {tasks_id}")
    for task in tasks_get_by_id:
        print(task)
