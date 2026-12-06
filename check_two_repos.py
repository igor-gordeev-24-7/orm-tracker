from database import SessionLocal
from models import Task
from repositories.task import TaskRepository
from repositories.user import UserRepository

EMAIL = "rollback@example.com"

def main():
    with SessionLocal() as session:
        user_repo = UserRepository(session)
        task_repo = TaskRepository(session)

        try:
            user = user_repo.create(name="Ольга", email=EMAIL)
            print(user)

            tasks = task_repo.create_many([
                Task(title="Временная 1", priority="low", user_id=user.id),
                Task(title="Временная 2", priority="low", user_id=user.id),
            ])
            print(f"Задачи созданы (flush): {[t.id for t in tasks]}")

        except RuntimeError as e:
            session.rollback()
            print(f"Перехвачено: {e}")
            print("rollback выполнен — изменения обоих репозиториев отменены")

    with SessionLocal() as session:
        user_repo = UserRepository(session)
        task_repo = TaskRepository(session)

        check_user = user_repo.get_by_email(EMAIL)
        print(f"\nПроверка в новой Session:")
        print(f"  get_by_email({EMAIL!r}) → {check_user!r}")
        assert check_user is None, "Пользователь сохранился, хотя должен был откатиться!"

if __name__ == "__main__":
    main()