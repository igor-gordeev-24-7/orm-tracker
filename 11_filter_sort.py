from sqlalchemy import select

from database import SessionLocal
from models import Task


def print_tasks(title: str, tasks: list[Task]) -> None:
    print(f"\n--- {title} ---")
    if not tasks:
        print("(нет задач)")
        return
    for task in tasks:
        status = "выполнена" if task.is_completed else "не выполнена"
        print(f"{task.id} | {task.title} | {task.priority} | {status}")


def main():
    with SessionLocal() as session:
        stms_1 = select(Task).where(Task.is_completed.is_(False)).order_by(Task.id)
        tasks_1 = session.scalars(stms_1).all()
        print_tasks("Невыполнненые задачи", tasks_1)

        stmt_2 = select(Task).where(Task.priority == ('high')).order_by(Task.id)
        tasks_2 = session.scalars(stmt_2).all()
        print_tasks("Задачи с приорететом high", tasks_2)

        stmt_3 = select(Task).where(Task.user_id == 1).order_by(Task.title)
        tasks_3 = session.scalars(stmt_3).all()
        print_tasks("Задачи пользователя user_id=1 (по названию)", tasks_3)

if __name__ == "__main__":
    main()