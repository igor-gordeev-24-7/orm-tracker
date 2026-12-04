from sqlalchemy import select

from models import Task


class TaskRepository:
    def __init__(self, session):
        self.session = session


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



