from sqlalchemy.orm import Session

from database import SessionLocal
from models import Task


def get_task_by_id(task_id) -> Task:
    with SessionLocal() as session:
        return session.get(Task, task_id)


def main() -> None:
    task_id = int(input("Task ID: "))

    task = get_task_by_id(task_id)

    if task is None:
        print(f"Задача с ID={task_id}: Задача не найдена")
        return

    status = "выполнена" if task.is_completed else "не выполнена"
    print(
        f"Задача с ID={task_id}: "
        f"{task.title} | {task.priority} | {status}"
    )

if __name__ == "__main__":
    main()