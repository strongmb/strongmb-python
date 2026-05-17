from .client import Client
from .resources.account import Account
from .resources.airtime import Airtime
from .resources.data import Data


class Strongmb:
    def __init__(self, api_key: str, *, sandbox: bool = False):
        client       = Client(api_key, sandbox)
        self.account = Account(client)
        self.airtime = Airtime(client)
        self.data    = Data(client)
