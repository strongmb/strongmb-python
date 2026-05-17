import time
from strongmb import Strongmb, ApiError, AuthError, StrongmbError

strongmb = Strongmb("your_api_key_here")


# ── Get data plans / product codes ────────────────────────────────────────────
try:
    response = strongmb.data.plans()

    for biller in response.data()["billers"]:
        print(biller["name"])

        for product_type, product in biller["products"].items():
            print(f"  {product_type.upper()}")

            for plan in product["plans"]:
                mb   = plan["bundle_size_mb"]
                size = f"{mb / 1024:.1f}GB" if mb >= 1024 else f"{mb}MB"
                print(f"    [{plan['product_code']}] {size} — ₦{plan['amount']:,} / {plan['validity']}")

        print()
except ApiError as e:
    print(f"Error: {e}")


# ── Purchase a data plan ──────────────────────────────────────────────────────
try:
    response = strongmb.data.purchase(
        phone="08012345678",
        product_code="smb_air_sme_ec9e4",
        reference=f"MYAPP{int(time.time())}",
    )

    if response.successful():
        data = response.data()
        print("Data sent!")
        print(f"Provider:  {data['provider']}")
        print(f"Recipient: {data['recipient']}")
        print(f"Plan:      {data['plan']} ({data['data_type']})")
        print(f"Validity:  {data['validity']}")
        print(f"Amount:    ₦{data['amount']:,}")
        print(f"Reference: {data['reference']}")
        print(f"Balance:   ₦{data['balance_after']:,}")

    elif response.processing():
        print("Processing — poll by reference to check status.")
        print(f"Reference: {response.data()['reference']}")

    elif response.failed():
        print("Transaction failed. Check status and contact support if wallet was debited.")
        print(f"Reference: {response.data()['reference']}")

except AuthError:
    print("Invalid API key.")
except ApiError as e:
    print(f"Error [{e.get_api_code()}]: {e}")
    print(f"Trace ID: {e.get_trace_id()}")
except StrongmbError as e:
    print(f"Network error: {e}")
