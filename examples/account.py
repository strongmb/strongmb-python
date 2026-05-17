from strongmb import Strongmb, ApiError, AuthError, StrongmbError

strongmb = Strongmb("your_api_key_here")


# ── User profile ──────────────────────────────────────────────────────────────
try:
    response = strongmb.account.user()
    account  = response.data()["account"]

    print(f"Name:   {account['name']}")
    print(f"Phone:  {account['phone']}")
    print(f"Status: {account['account_status']}")
    print(f"KYC:    {account['kyc_status']}")
except AuthError:
    print("Invalid API key.")
except ApiError as e:
    print(f"Error: {e}")

print()


# ── Wallets ───────────────────────────────────────────────────────────────────
try:
    response = strongmb.account.wallets()

    for wallet in response.data()["wallets"]:
        print(f"Wallet:  {wallet['type']}")
        print(f"Balance: ₦{wallet['balance']:,.2f}")
        print(f"Status:  {wallet['status']}")
        print()
except ApiError as e:
    print(f"Error: {e}")


# ── Transaction history ───────────────────────────────────────────────────────
try:
    response = strongmb.account.transactions()
    data     = response.data()

    print(f"Total transactions: {data['count']}")
    print()

    for txn in data["transactions"]:
        print(f"[{txn['status']}] {txn['type'].upper()} — ₦{txn['amount']:,.2f} ({txn['reference']})")
except ApiError as e:
    print(f"Error: {e}")



# ── Single transaction by reference ──────────────────────────────────────────
try:
    response = strongmb.account.transaction("SMB-D-2605151149272145-E4B08DDB")
    txn      = response.data()["transaction"]

    print(f"Reference: {txn['reference']}")
    print(f"Type:      {txn['type']}")
    print(f"Amount:    ₦{txn['amount']:,.2f}")
    print(f"Status:    {txn['status']}")
except ApiError as e:
    print(f"Error [{e.get_api_code()}]: {e}")
except StrongmbError as e:
    print(f"Network error: {e}")
