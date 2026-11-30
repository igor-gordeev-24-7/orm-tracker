from database import SessionLocal
from models import Task


def delete_task(task_id: int) -> bool:
    with SessionLocal() as session:
        task = session.get(Task, task_id)

        if task is None:
            print(f"Ошибка: задача с ID={task_id} не найдена")
            return False

        session.delete(task)
        session.commit()

        return True


def show_task(task_id: int) -> None:
    with SessionLocal() as session:
        task = session.get(Task, task_id)
        if task is None:
            print(f"Задача ID={task_id}: не найдена")
            return
        status = "выполнена" if task.is_completed else "не выполнена"
        print(f"ID={task.id} | {task.title} | {task.priority} | {status}")

def main() -> None:
    # show_task(5)
    delete_task(5)
    # show_task(5)
    # delete_task(999)

if __name__ == "__main__":
    main()
