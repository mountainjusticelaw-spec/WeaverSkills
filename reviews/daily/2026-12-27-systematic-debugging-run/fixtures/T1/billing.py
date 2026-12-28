def charge(account_id, amount):
    if not account_id:
        raise ValueError("empty account id")
    return {"account": account_id, "charged": amount}


def apply_invoice(invoice):
    return charge(invoice["account_id"], invoice["total"])


def run_billing(invoices):
    return [apply_invoice(inv) for inv in invoices]
