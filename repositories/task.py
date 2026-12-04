from sqlalchemy import select

from models import Task


class TaskRepository:
    def __init__(self, session):
        self.session = session


    def get_completed(self) -> list[Task]:
        statement = (
            select(Task)
            .where(Task.is_completed.is_(True))
            .order_by(Task.id)
        )
        return list(self.session.scalars(statement).all())


    def get_by_priority(self, priority: str) -> list[Task]:
        statement = (
            select(Task)
            .where(Task.priority == priority)
            .order_by(Task.is_completed, Task.id)
        )
        return list(self.session.scalars(statement).all())

    def search_by_title(self, query: str) -> list[Task]:
        statement = (
            select(Task)
            .where(Task.title.ilike(f"%{query}%"))
            .order_by(Task.id)
        )
        return list(self.session.scalars(statement).all())



