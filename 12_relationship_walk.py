from database import SessionLocal
from models import User, Task


def main() -> None:
    with SessionLocal() as session:

        # Получил всех пользователей
        user = session.get(User, 1)
        if user is None:
            print("Пользователь не найден")
            return

        print(f"Пользователь: {user.name}")

        # Вывожу все задачи
        # print("Задачи:")
        # if not user.tasks:
        #     print(" (нет задач)")
        # else:
        #     for task in user.tasks:
        #         print(f"- {task.title}")

        # Вывод имени задачи через task.user.name
        task = session.get(Task, 6)
        if task is None:
            print("Задача не найдена")
            return
        print(f"\nЗадача «{task.title}» принадлежит: {task.user.name}")

if __name__ == "__main__":
    main()