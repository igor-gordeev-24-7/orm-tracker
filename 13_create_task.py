from database import SessionLocal
from models import Task, User


def create_task(
    user_id: int,
    title: str,
    description: str | None = None,
    priority: str = "low",
) -> Task | None:
    with SessionLocal() as session:
        user = session.get(User, user_id)
        if user is None:
            print(f"Ошибка: пользователь с ID={user_id} не найден")
            return None

        task = Task(
            title=title,
            description=description,
            priority=priority,
            user=user,
        )
        session.add(task)
        session.commit()

        # commit пометил атрибуты expired → перезагружаем из БД,
        # пока сессия ещё открыта
        session.refresh(task)

        # отсоединяем от сессии: объект detached, но атрибуты загружены
        session.expunge(task)
        return task

def main() -> None:
    task=create_task(
        user_id=1,
        title="Купить молоко",
        description="2 литра, 3.2%",
        priority="medium",
    )
    if task is not None:
        print(f"Создана задача ID={task.id}: {task.title} (user_id={task.user_id})")

if __name__ == "__main__":
    main()