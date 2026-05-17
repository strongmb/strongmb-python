from .resource import Resource
from ..response import Response


class Data(Resource):
    def plans(self) -> Response:
        return self._client.get("products/internet")

    def purchase(self, *, phone: str, product_code: str, reference: str) -> Response:
        return self._client.post("purchases/data", {
            "phone":        phone,
            "product_code": product_code,
            "reference":    reference,
        })
