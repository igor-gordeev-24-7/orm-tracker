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