from ..client import Client


class Resource:
    def __init__(self, client: Client):
        self._client = client
