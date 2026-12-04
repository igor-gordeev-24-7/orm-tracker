from database import SessionLocal
from repositories.task import TaskRepository

with SessionLocal() as session:
    task_repo = TaskRepository(session)
    tasks = task_repo.get_completed()
    for task in tasks:
        print(task)

