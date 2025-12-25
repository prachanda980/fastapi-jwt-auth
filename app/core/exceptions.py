class AppException(Exception):
    def __init__(self, code: str, message: str, status_code: int):
        self.code = code
        self.message = message
        self.status_code = status_code


class UserNotFound(AppException):
    def __init__(self):
        super().__init__("USER_NOT_FOUND", "User not found", 404)


class InvalidCredentials(AppException):
    def __init__(self):
        super().__init__("INVALID_CREDENTIALS", "Invalid email or password", 401)


class TokenInvalid(AppException):
    def __init__(self):
        super().__init__("INVALID_TOKEN", "Invalid or expired token", 401)
