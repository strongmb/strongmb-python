import requests

from .response import Response
from .exceptions import AuthError, ApiError, StrongmbError

LIVE_URL    = "https://api.strongmb.ng/v1/"
SANDBOX_URL = "https://sandbox.api.strongmb.ng/v1/"


class Client:
    def __init__(self, api_key: str, sandbox: bool = False):
        self._base_url = SANDBOX_URL if sandbox else LIVE_URL
        self._session  = requests.Session()
        self._session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Accept":        "application/json",
            "Content-Type":  "application/json",
        })

    def get(self, endpoint: str) -> Response:
        return self._request("GET", endpoint)

    def post(self, endpoint: str, body: dict = None) -> Response:
        return self._request("POST", endpoint, body)

    def _request(self, method: str, endpoint: str, body: dict = None) -> Response:
        url = self._base_url + endpoint

        try:
            res = self._session.request(method, url, json=body)
        except requests.exceptions.ConnectionError as e:
            raise StrongmbError(f"Network error: {e}") from e
        except requests.exceptions.RequestException as e:
            raise StrongmbError(f"Request failed: {e}") from e

        try:
            data = res.json()
        except ValueError as e:
            raise StrongmbError("Invalid JSON response from API.") from e

        if res.status_code == 401:
            raise AuthError(data.get("message", "Unauthorized."), data)

        if res.status_code >= 400:
            raise ApiError(
                data.get("message", "API error."),
                data.get("metadata", {}).get("code", "ERR_UNKNOWN"),
                res.status_code,
                data,
            )

        return Response(data, res.status_code)
