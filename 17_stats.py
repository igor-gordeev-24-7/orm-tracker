from sqlalchemy import select, func

from database import SessionLocal
from models import Task


def main() -> None:
    with SessionLocal() as session:
        stmt = select(
            func.count(Task.id).label("count"),
            func.count(Task.id).filter(Task.is_completed.is_(True)).label("done"),
        )
        total, done = session.execute(stmt).one()
        if total == 0:
            print("Задач нет, статистика пуста")
            return

        percent = done / total * 100
        print(f"Выполнено {done} из {total} задач: {percent:.1f}%")


if __name__ == "__main__":
    main()