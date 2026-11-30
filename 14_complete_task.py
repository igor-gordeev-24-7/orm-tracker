from database import SessionLocal
from models import Task


def complete_task(task_id: int) -> bool:
    with SessionLocal() as session:
        task = session.get(Task, task_id)

        if task is None:
            print(f"Ошибка: задача с ID={task_id} не найдена")
            return False

        task.is_completed = True
        session.commit()
        print(f"Задача ID={task_id} отмечена как выполненная")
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
    # до
    show_task(1)

    # обновляем
    complete_task(1)

    # после — новый SELECT в новой сессии
    show_task(1)

    # неизвестный ID
    complete_task(999)

if __name__ == "__main__":
    main()