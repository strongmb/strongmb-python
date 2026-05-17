from .resource import Resource
from ..response import Response


class Airtime(Resource):
    def plans(self) -> Response:
        return self._client.get("products/airtime")

    def purchase(self, *, phone: str, product_code: str, amount: str, reference: str) -> Response:
        return self._client.post("purchases/airtime", {
            "phone":        phone,
            "product_code": product_code,
            "amount":       amount,
            "reference":    reference,
        })
