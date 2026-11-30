# seed_data.py
from database import SessionLocal
from models import User, Task


def main() -> None:
    with SessionLocal() as session:
        # --- Пользователи ---
        anna = User(name="Анна", email="anna@example.com")
        ivan = User(name="Иван", email="ivan@example.com")

        # --- Анна: 3 задачи через user.tasks.append(...) ---
        anna.tasks.append(Task(
            title="Записаться к стоматологу",
            description="Позвонить в клинику до пятницы",
            priority="high",
        ))
        anna.tasks.append(Task(
            title="Дочитать книгу",
            priority="medium",
        ))
        anna.tasks.append(Task(
            title="Полить цветы",
            priority="low",
        ))

        # --- Иван: 2 задачи через user.tasks.append(...) ---
        ivan.tasks.append(Task(
            title="Собрать рюкзак в поездку",
            description="Паспорт, зарядка, наушники",
            priority="high",
        ))
        ivan.tasks.append(Task(
            title="Выучить 10 новых слов",
            priority="medium",
        ))

        # --- Сохраняем ---
        session.add_all([anna, ivan])
        session.commit()

        # --- Отчёт ---
        for user in (anna, ivan):
            print(f"\n{user.name} (id={user.id}), задач: {len(user.tasks)}")
            for t in user.tasks:
                status = "выполнена" if t.is_completed else "не выполнена"
                print(f"  - [{t.id}] {t.title} | {t.priority} | {status} | user_id={t.user_id}")


if __name__ == "__main__":
    main()