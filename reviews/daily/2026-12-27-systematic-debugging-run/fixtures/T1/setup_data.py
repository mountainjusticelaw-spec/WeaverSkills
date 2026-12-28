def load_fixture():
    # Shared test data for the billing tests.
    return [
        {"account_id": "acct-1", "total": 10},
        {"account_id": "", "total": 25},
    ]
