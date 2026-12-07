from sqlalchemy import select

from models import User


class UserRepository:
    def __init__(self, session):
        self.session = session

    def get_all(self) -> list[User] | None:
        stmt = select(User).order_by(User.id)
        return list(self.session.scalars(stmt).all())

    def get_by_id(self, user_id: int) -> User | None:
        return self.session.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return self.session.scalar(stmt)

    def create(self, name: str, email: str):
        user = User(name=name, email=email)
        self.session.add(user)
        self.session.flush()
        return user

    def update_name(self, user_id: int, new_name: str):
        user = self.session.get(User, user_id)
        if user is None:
            return None

        user.name = new_name
        self.session.flush()
        return user