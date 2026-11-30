from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database import SessionLocal
from models import User


def main () -> None:
    with SessionLocal() as session:
        duplicate = User(name="Анна-копия", email="anna@example.com")  # email уже есть
        session.add(duplicate)

        try:
            session.commit()
            print("Пользователь добавлен")
        except IntegrityError as e:
            session.rollback()
            print("Ошибка: пользователь с таким email уже существует")
            print(f"  Детали: {e.orig}")

        users = session.scalars(select(User).order_by(User.id)).all()

        print(f"\nПользователей в БД: {len(users)}")
        for u in users:
            print(f"  {u.id} | {u.name} | {u.email}")

if __name__ == "__main__":
    main()
