from backend.shared.errors import ConflictError, NotFoundError, UnauthorizedError


class UserNotFoundError(NotFoundError):
    MESSAGE = "Such user does not exist"


class InvalidCredentialsError(UnauthorizedError):
    MESSAGE = "Given credentials are not valid for authentication"


class UsernameExistsError(ConflictError):
    MESSAGE = "Username already exists"
