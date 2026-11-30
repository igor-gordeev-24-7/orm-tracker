from sqlalchemy import select
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Task


def main() -> None:
    with SessionLocal() as session:
        stmt = select(Task).order_by(Task.id)
        tasks = session.scalars(stmt).all()

        for task in tasks:
            status = "выполнена" if task.is_completed else "не выполнена"
            print(f"{task.id} | {task.title} | {task.priority} | {status}")

if __name__ == "__main__":
    main()