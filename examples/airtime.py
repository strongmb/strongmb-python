import time
from strongmb import Strongmb, ApiError, AuthError, StrongmbError

strongmb = Strongmb("your_api_key_here")


# ── Get airtime plans / product codes ─────────────────────────────────────────
try:
    response = strongmb.airtime.plans()

    for biller in response.data()["billers"]:
        print(biller["name"])

        for product in biller["products"].values():
            for plan in product["plans"]:
                print(f"  [{plan['product_code']}] {plan['name']} — {plan['discount']}% discount")

        print()
except ApiError as e:
    print(f"Error: {e}")


# ── Purchase airtime ──────────────────────────────────────────────────────────
try:
    response = strongmb.airtime.purchase(
        phone="08012345678",
        product_code="smb_mtna_vtu",
        amount="100",
        reference=f"MYAPP{int(time.time())}",
    )

    if response.successful():
        data = response.data()
        print("Airtime sent!")
        print(f"Provider:  {data['provider']}")
        print(f"Recipient: {data['recipient']}")
        print(f"Amount:    ₦{data['airtime_amount']}")
        print(f"Reference: {data['reference']}")
        print(f"Balance:   ₦{data['balance_after']}")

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
