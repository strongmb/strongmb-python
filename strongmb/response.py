class Response:
    def __init__(self, raw: dict, http_status: int):
        self._raw         = raw
        self._http_status = http_status

    def ok(self) -> bool:
        return self._raw.get("status", False)

    def message(self) -> str:
        return self._raw.get("message", "")

    def data(self):
        return self._raw.get("data")

    def code(self) -> str:
        return self._raw.get("metadata", {}).get("code", "")

    def trace_id(self) -> str:
        return self._raw.get("metadata", {}).get("trace_id", "")

    def http_status(self) -> int:
        return self._http_status

    def to_dict(self) -> dict:
        return self._raw

    def successful(self) -> bool:
        return self.code() == "TRANSACTION_SUCCESSFUL"

    def processing(self) -> bool:
        return self.code() == "ERR_TRANSACTION_PROCESSING"

    def failed(self) -> bool:
        return self.code() == "ERR_TRANSACTION_FAILED"
