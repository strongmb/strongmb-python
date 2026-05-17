from .strongmb_error import StrongmbError


class ApiError(StrongmbError):
    def __init__(self, message: str, api_code: str, http_status: int, body: dict = {}):
        super().__init__(message)
        self.api_code    = api_code
        self.http_status = http_status
        self.body        = body

    def get_api_code(self) -> str:
        return self.api_code

    def get_http_status(self) -> int:
        return self.http_status

    def get_body(self) -> dict:
        return self.body

    def get_trace_id(self) -> str:
        return self.body.get("metadata", {}).get("trace_id", "")
