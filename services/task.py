import re

from sqlalchemy.orm import Session

from exceptions import UserNotFoundError, TaskNotFoundError, TaskActionForbiddenError
from models import Task
from repositories.task import TaskRepository
from repositories.user import UserRepository

ALLOWED_PRIORITIES = {"low", "medium", "high"}

class TaskService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.tasks = TaskRepository(session)
        self.users = UserRepository(session)

    def get_user_tasks(self, user_id: int) -> list[Task]:
        user = self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)
        return self.tasks.get_by_user(user_id)


    def create_task(
        self,
        user_id: int,
        title: str,
        priority: str = "low",
        description: str | None = None,
    ) -> Task:
        user = self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        title = re.sub(r"\s+", " ", title.strip())

        if not (3 <= len(title) <= 100):
            raise ValueError("Длина названия должна быть от 3 до 100 символов")

        priority = priority.strip().lower()
        if priority not in ALLOWED_PRIORITIES:
            raise ValueError(
                f"Недопустимый приоритет {priority}."
                f"Разрешены: {sorted(ALLOWED_PRIORITIES)}"
            )

        task = Task(
            title=title,
            priority=priority,
            description=description,
            user_id=user_id,
        )
        self.session.add(task)
        self.session.commit()

        return task

    def rename_task(self, task_id: int, new_title: str) -> Task:
        task = self.tasks.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        new_title = re.sub(r"\s+", " ", new_title.strip())

        if not (3 <= len(new_title) <= 100):
            raise ValueError("Длина названия должна быть от 3 до 100 символов")

        if new_title == task.title:
            raise TaskActionForbiddenError(
                task_id,
                reason="новое название совпадает со старым"
            )

        task.title = new_title
        self.session.commit()
        return task

    def complete_task(self, task_id: int) -> Task:
        task = self.tasks.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        if task.is_completed:
            raise TaskActionForbiddenError(
                task_id,
                reason="задача уже выполнена"
            )

        updated = self.tasks.complete_task(task_id)

        self.session.commit()
        return updated

    def delete_task(self, task_id: int) -> bool:
        task = self.tasks.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        if task.is_completed:
            raise TaskActionForbiddenError(
                task_id,
                reason="нельзя удалить выполненную задачу")
        if task.priority == "high":
            raise TaskActionForbiddenError(
                task_id,
                reason="нельзя удалить задачу с приоритетом high")

        deleted = self.tasks.delete_task(task_id)

        self.session.commit()
        return deleted

    def create_task_for_email(
        self,
        email: str,
        title: str,
        priority: str = "low",
    ) -> Task:
        email = email.strip().lower()

        user = self.users.get_by_email(email)
        if user is None:
            raise UserNotFoundError(email)

        title = re.sub(r"\s+", " ", title.strip())

        if not (3 <= len(title) <= 100):
            raise ValueError("Длина названия должна быть от 3 до 100 символов")

        priority = priority.strip().lower()
        if priority not in ALLOWED_PRIORITIES:
            raise ValueError(
                f"Недопустимый приоритет {priority!r}. "
                f"Разрешены: {sorted(ALLOWED_PRIORITIES)}"
            )

        task = Task(
            title=title,
            priority=priority,
            user_id=user.id,
        )

        self.tasks.session.add(task)
        self.tasks.session.commit()

        self.session.commit()
        return task

    def get_user_stats(self, user_id: int) -> dict:
        user = self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        total = self.tasks.count_all_by_user(user_id)
        completed = self.tasks.count_completed(user_id)
        active = total - completed
        percent = round(completed / total * 100, 1) if total else 0.0

        return {
            "total": total,
            "completed": completed,
            "active": active,
            "completion_percent": percent,
        }

    def complete_all_for_user(self, user_id: int) -> int:
        user = self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        tasks = self.tasks.get_by_status(user_id, is_completed=False)
        if not tasks:
            return 0

        for task in tasks:
            task.is_completed = True

        self.session.flush()
        self.session.commit()
        return len(tasks)


