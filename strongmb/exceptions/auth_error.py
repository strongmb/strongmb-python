from .api_error import ApiError


class AuthError(ApiError):
    def __init__(self, message: str = "Unauthorized. Invalid or missing API key.", body: dict = {}):
        super().__init__(message, "ERR_UNAUTHENTICATED", 401, body)
