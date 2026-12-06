from database import SessionLocal
from models import User, Task
from repositories.task import TaskRepository

def main() -> None:
    with SessionLocal() as session:
        task_repo = TaskRepository(session)

        # 1
        tasks = task_repo.get_completed()
        print(f"Задачи по статусу выполнения")
        for task in tasks:
            print(task)

        # 2
        priority = "low"
        tasks_priority = task_repo.get_by_priority(priority)
        print(f"Задачи по приоритету: {priority} ")
        for task in tasks_priority:
            print(task)

        # 3
        search_title = "ОТЧЕТ"
        tasks_search_by_title = task_repo.search_by_title(search_title)
        print(f"Задачи по названию: {search_title}")
        for task in tasks_search_by_title:
            print(task)

        # 4
        user_uncompleted_id = 1
        tasks_user_uncompleted = task_repo.get_user_uncompleted(user_uncompleted_id)
        print(f"Задачи не выполненные по пользователю c id: {user_uncompleted_id}")
        for task in tasks_user_uncompleted:
            print(task)

        # 5
        tasks_id = [1, 3, 11]
        tasks_get_by_ids = task_repo.get_by_ids(tasks_id)
        print(f"Задачи по нескольким id: {tasks_id}")
        for task in tasks_get_by_ids:
            print(task)

        # 6
        user = session.get(User, 1)
        if user is None:
            print("\nНет пользователя с ID=1 - сид не запущен")
            return None

        new_tasks = [
            Task(title="Новая A", priority="low", user=user),
            Task(title="Новая B", priority="medium", user=user),
            Task(title="Новая C", priority="high", user=user),
        ]

        print(f"\n6. create_many: ID до flush = {[t.id for t in new_tasks]}")
        created = task_repo.create_many(new_tasks)
        print(f"   ID после flush = {[t.id for t in created]}")

        session.commit()
        check = task_repo.get_by_ids([t.id for t in created])
        print(f"Проверка: найдено в БД = {len(check)} из {len(created)}")

        # 7
        updated = task_repo.update_description(task_id=3, new_description="Новое описание")
        if updated is None:
            print("Задача не найдена")
        else:
            print(f"Описание обновлено: {updated.description!r}")
        session.commit()
        print("commit выполнен")

        # 8
        updated = task_repo.update_priority(task_id=1, new_priority="high")
        if updated is None:
            print("Задача не найдена")
        else:
            print(f"Приоритет обновлён: {updated.priority!r}")

        session.commit()
        return None


if __name__ == "__main__":
    main()