from database import SessionLocal
from models import Task
from repositories.task import TaskRepository
from repositories.user import UserRepository


def main():
    with SessionLocal() as session:
        user_repo = UserRepository(session)
        task_repo = TaskRepository(session)

        # Создание пользователя
        user = user_repo.create(name="Ольга", email="olga11@example.com")
        print(user)

        # Создание задач
        tasks = task_repo.create_many([
            Task(title="Задача 1 для Ольги", priority="high", user_id=user.id),
            Task(title="Задача 2 для Ольги", priority="low", user_id=user.id),
        ])

        # Фиксируем пользователя и все задачи
        session.commit()

        check_user = user_repo.get_by_email("olga11@example.com")
        check_tasks = task_repo.get_user_uncompleted(check_user.id)
        print(f"\nПроверка из БД:")
        print(f"  пользователь: id={check_user.id}, name={check_user.name!r}")
        print(f"  задач: {len(check_tasks)}")
        for t in check_tasks:
            print(f"    {t.id} | {t.title} | user_id={t.user_id}")

if __name__ == "__main__":
    main()