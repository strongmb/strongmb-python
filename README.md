# Strongmb Python SDK

Official Python SDK for the [Strongmb API](https://developers.strongmb.ng) — Nigeria's #1 bill payment platform.

> For the full API reference and endpoint details, visit **[developers.strongmb.ng](https://developers.strongmb.ng)**.

---

## Requirements

- Python 3.8+

## Installation

```bash
pip install strongmb
```

---

## Quick Start

```python
from strongmb import Strongmb

client = Strongmb("your-api-key")

response = client.data.purchase(
    phone="08012345678",
    product_code="smb_mtn_sme_1gb_30days",
    reference="MYAPP123456",
)

if response.successful():
    print("Data sent! Reference:", response.data()["reference"])
elif response.processing():
    print("Processing — poll by reference to check status.")
elif response.failed():
    print("Transaction failed. Contact support if wallet was debited.")
```

---

## Authentication

Get your API key from the **Developer** tab in your [Strongmb dashboard](https://dashboard.strongmb.ng).

```python
# Live mode
client = Strongmb("your-api-key")

# Sandbox / test mode
client = Strongmb("your-api-key", sandbox=True)
```

---

## Data

```python
# List all available data plans and product codes
response = client.data.plans()
billers  = response.data()["billers"]

# Purchase a data plan
response = client.data.purchase(
    phone="08012345678",
    product_code="smb_mtn_sme_1gb_30days",
    reference="MYAPP_UNIQUE_REF_001",
)
```

## Airtime

```python
# List all airtime providers and product codes
response = client.airtime.plans()

# Top up airtime
response = client.airtime.purchase(
    phone="08012345678",
    product_code="smb_mtn_vtu",
    amount="100",
    reference="MYAPP_UNIQUE_REF_002",
)
```

## Account

```python
# Authenticated user profile
response = client.account.user()

# Wallet balances
response = client.account.wallets()

# Transaction history
response = client.account.transactions()

# Single transaction by reference
response = client.account.transaction("MYAPP_UNIQUE_REF_001")
```

---

## Response

Every method returns a `Response` object:

```python
response.ok()           # bool   — True when the API status is successful
response.message()      # str    — human-readable message from the API
response.data()         # dict   — the response payload
response.code()         # str    — machine-readable code (e.g. TRANSACTION_SUCCESSFUL)
response.trace_id()     # str    — use this when contacting support
response.http_status()  # int    — HTTP status code
response.to_dict()      # dict   — full raw response

# Purchase transaction helpers
response.successful()   # True when code == TRANSACTION_SUCCESSFUL
response.processing()   # True when still being processed — poll by reference
response.failed()       # True when transaction failed — wallet may have been debited
```

### Handling all purchase outcomes

```python
if response.successful():
    data = response.data()
    print("Done! Reference:", data["reference"])

elif response.processing():
    # Request accepted but not yet fulfilled.
    # Poll client.account.transaction(reference) until it resolves.
    print("Processing — reference:", response.data()["reference"])

elif response.failed():
    # Transaction was attempted but failed.
    # Provide the trace ID to support if the wallet was debited.
    print("Failed. Trace ID:", response.trace_id())
```

---

## Error Handling

```python
from strongmb import Strongmb, ApiError, AuthError, StrongmbError

try:
    response = client.data.purchase(...)

except AuthError:
    # HTTP 401 — invalid or missing API key
    print("Invalid API key.")

except ApiError as e:
    # HTTP 4xx / 5xx — the API returned an error
    print(e)                    # Human-readable message
    print(e.get_api_code())     # e.g. ERR_INSUFFICIENT_BALANCE
    print(e.get_http_status())  # e.g. 402
    print(e.get_trace_id())     # Send this to developers@strongmb.ng

except StrongmbError as e:
    # Network error or unexpected failure
    print(f"Network error: {e}")
```

### Exception hierarchy

```
StrongmbError      — base: network errors, unexpected failures
  └── ApiError     — HTTP 4xx/5xx returned by the API
        └── AuthError — HTTP 401: invalid or missing API key
```

---

## Notes

- Always use a **unique `reference`** per transaction — duplicate references will be rejected.
- References must contain only `a-zA-Z0-9` characters. No spaces, dashes, or special characters.
- Call `client.data.plans()` or `client.airtime.plans()` to discover valid `product_code` values before purchasing.

---

## Links

- [Full API Documentation](https://developers.strongmb.ng)
- [Dashboard](https://dashboard.strongmb.ng)
- [PyPI](https://pypi.org/project/strongmb)
- [Support](mailto:developers@strongmb.ng)

## License

MIT
