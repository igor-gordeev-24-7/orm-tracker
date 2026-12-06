class AppError(Exception):
    pass

class UserNotFoundError(AppError):
    def __init__(self, user_id: int | str) -> None:
        self.id = id
        super().__init__(f"Пользователь не найден: id={user_id}")

class TaskNotFoundError(AppError):
    def __init__(self, task_id: int | str) -> None:
        self.id = id
        super().__init__(f"Задача не найден: id={task_id}")

class TaskActionForbiddenError(AppError):
    def __init__(self, task_id: int, reason: str = "") -> None:
        self.task_id = task_id
        self.reason = reason
        message = f"Действие с задачей id={task_id} запрещено"
        if reason:
            message += f": {reason}"
        super().__init__(message)