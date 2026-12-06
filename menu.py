# menu.py
from database import SessionLocal
from exceptions import (
    AppError,
    UserNotFoundError,
)
from services.task import TaskService


def ask(prompt: str) -> str:
    return input(prompt).strip()


def show_tasks(user_id: int) -> None:
    with SessionLocal() as session:
        task_service = TaskService(session)
        try:
            tasks = task_service.get_user_tasks(user_id)
        except UserNotFoundError as exc:
            print(f"Ошибка: {exc}")
            return

        if not tasks:
            print("У пользователя пока нет задач.")
            return

        print(f"Задачи пользователя id={user_id}:")
        for t in tasks:
            status = "выполнена" if t.is_completed else "не выполнена"
            print(f"  {t.id} | {t.title} | {t.priority} | {status}")


def create_task() -> None:
    with SessionLocal() as session:
        task_service = TaskService(session)
        email = ask("Email пользователя: ")
        title = ask("Название задачи: ")
        priority = ask("Приоритет (low/medium/high): ") or "low"
        try:
            task = task_service.create_task_for_email(email=email, title=title, priority=priority)
            print(f"Задача создана. ID={task.id}")
        except (AppError, ValueError) as exc:
            print(f"Ошибка: {exc}")


def rename_task() -> None:
    with SessionLocal() as session:
        task_service = TaskService(session)
        try:
            task_id = int(ask("ID задачи: "))
        except ValueError:
            print("Ошибка: ID должен быть числом")
            return
        new_title = ask("Новое название: ")
        try:
            task = task_service.rename_task(task_id, new_title)
            print(f"Задача {task.id} переименована: {task.title!r}")
        except (AppError, ValueError) as exc:
            print(f"Ошибка: {exc}")


def complete_task() -> None:
    with SessionLocal() as session:
        task_service = TaskService(session)
        try:
            task_id = int(ask("ID задачи: "))
        except ValueError:
            print("Ошибка: ID должен быть числом")
            return
        try:
            task = task_service.complete_task(task_id)
            print(f"Задача {task.id} выполнена.")
        except (AppError, ValueError) as exc:
            print(f"Ошибка: {exc}")


def delete_task() -> None:
    with SessionLocal() as session:
        task_service = TaskService(session)
        try:
            task_id = int(ask("ID задачи: "))
        except ValueError:
            print("Ошибка: ID должен быть числом")
            return
        try:
            task_service.delete_task(task_id)
            print(f"Задача {task_id} удалена.")
        except (AppError, ValueError) as exc:
            print(f"Ошибка: {exc}")


def main_menu() -> None:
    actions = {
        "1": ("Показать задачи пользователя", show_tasks),
        "2": ("Создать задачу", create_task),
        "3": ("Переименовать задачу", rename_task),
        "4": ("Выполнить задачу", complete_task),
        "5": ("Удалить задачу", delete_task),
        "0": ("Выход", None),
    }

    while True:
        print("\n=== Меню ===")
        for key, (label, _) in actions.items():
            print(f"  {key}. {label}")

        choice = ask("Выбор: ")
        if choice == "0":
            print("До свидания.")
            return

        entry = actions.get(choice)
        if entry is None:
            print("Неверный пункт меню")
            continue

        _, handler = entry
        if handler is None:
            return

        if handler is show_tasks:
            try:
                user_id = int(ask("ID пользователя: "))
            except ValueError:
                print("Ошибка: ID должен быть числом")
                continue
            handler(user_id)
        else:
            handler()


if __name__ == "__main__":
    main_menu()