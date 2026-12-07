from sqlalchemy import select, func

from models import Task


class TaskRepository:
    def __init__(self, session):
        self.session = session

    def get_by_id(self, task_id: int) -> Task:
        return self.session.get(Task, task_id)

    # 1
    def get_completed(self) -> list[Task]:
        statement = (
            select(Task)
            .where(Task.is_completed.is_(True))
            .order_by(Task.id)
        )
        return list(self.session.scalars(statement).all())


    # 2
    def get_by_priority(self, priority: str) -> list[Task]:
        statement = (
            select(Task)
            .where(Task.priority == priority)
            .order_by(Task.is_completed, Task.id)
        )
        return list(self.session.scalars(statement).all())

    # 3
    def search_by_title(self, query: str) -> list[Task]:
        statement = (
            select(Task)
            .where(Task.title.ilike(f"%{query}%"))
            .order_by(Task.id)
        )
        return list(self.session.scalars(statement).all())

    # 4
    def get_user_uncompleted(
            self,
            user_id: int,
    ) -> list[Task]:
        statement = (
            select(Task)
            .where(
                Task.user_id == user_id,
                Task.is_completed.is_(False)
            )
            .order_by(Task.id)
        )
        return list(self.session.scalars(statement).all())


    # 5
    def get_by_ids(self, task_ids: list[int]) -> list[Task]:
        if not task_ids:
            return []
        statement = (
            select(Task)
            .where(Task.id.in_(task_ids))
            .order_by(Task.id)
        )
        return list(self.session.scalars(statement).all())

    # 6
    def create_many(
            self,
            tasks: list[Task],
    ) -> list[Task]:
        if not tasks:
            return []
        self.session.add_all(tasks)
        self.session.flush()
        return tasks

    # 7
    def update_description(
            self,
            task_id: int,
            new_description: str | None,
    ) -> Task | None:
        task = self.session.get(Task, task_id)
        if task is None:
            return None

        task.description = new_description
        self.session.add(task)
        return task

    # 8
    def update_priority(
            self,
            task_id: int,
            new_priority: str,
    ) -> Task | None:
        task = self.session.get(Task, task_id)
        if task is None:
            return None

        task.priority = new_priority
        self.session.add(task)
        return task

    # 9
    def change_owner(
            self,
            task_id: int,
            new_user_id: int,
    ) -> Task | None:
        task = self.session.get(Task, task_id)
        if task is None:
            return None

        task.user_id = new_user_id
        self.session.add(task)
        return task

    def count_all(self) -> int:
        stmt = select(func.count()).select_from(Task)
        return self.session.scalars(stmt) or 0

    def count_completed(self, user_id: int) -> int:
        stmt = (
            select(func.count())
            .select_from(Task)
            .where(
                Task.user_id == user_id,
                Task.is_completed.is_(True)
            )
        )
        return self.session.scalars(stmt) or 0

    def get_page(self, page: int, page_size: int) -> list[Task]:
        if page < 1:
            page = 1
        if page_size < 1:
            return []

        offset = (page - 1) * page_size
        stmt = (
            select(Task)
            .order_by(Task.id)
            .limit(page_size)
            .offset(offset)
        )
        return list(self.session.scalars(stmt).all())

    def find(
        self,
        user_id: int | None = None,
        priority: str | None = None,
        is_completed: bool | None = None,
    ) -> list[Task]:
        stmt = select(Task)

        if user_id is not None:
            stmt = stmt.where(Task.user_id == user_id)
        if priority is not None:
            stmt = stmt.where(Task.priority == priority)
        if is_completed is not None:
            stmt = stmt.where(Task.is_completed.is_(is_completed))

        stmt = stmt.order_by(Task.id)
        return list(self.session.scalars(stmt).all())

    def get_by_user(self, user_id: int) -> list[Task]:
        stmt = (
            select(Task)
            .where(Task.user_id == user_id)
            .order_by(Task.is_completed, Task.id)
        )
        return list(self.session.scalars(stmt).all())

    def get_by_status(self, user_id: int, is_completed: bool) -> list[Task]:
        stmt = (
            select(Task)
            .where(
                Task.user_id == user_id,
                Task.is_completed.is_(is_completed),
            )
            .order_by(Task.id)
        )
        return list(self.session.scalars(stmt).all())

    def update_title(
            self,
            task_id: int,
            new_title: str | None
    ) -> Task | None:
        task = self.session.get(Task, task_id)
        if task is None:
            return None

        task.title = new_title
        self.session.flush()
        return task

    def complete_task(self, task_id: int) -> Task | None:
        task = self.session.get(Task, task_id)
        if task is None:
            return None

        task.is_completed = True
        self.session.flush()
        return task

    def delete_task(self, task_id: int) -> bool:
        task = self.session.get(Task, task_id)
        if task is None:
            return False

        self.session.delete(task)
        self.session.flush()
        return True

    def count_all_by_user(self, user_id: int) -> int:
        stmt = (
            select(func.count())
            .select_from(Task)
            .where(Task.user_id == user_id)
        )
        return self.session.scalar(stmt) or 0