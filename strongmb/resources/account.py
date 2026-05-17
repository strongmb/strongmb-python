from .resource import Resource
from ..response import Response


class Account(Resource):
    def user(self) -> Response:
        return self._client.get("user")

    def wallets(self) -> Response:
        return self._client.get("wallets")

    def transactions(self) -> Response:
        return self._client.get("transactions")

    def transaction(self, reference: str) -> Response:
        return self._client.get(f"transactions/{reference}")
