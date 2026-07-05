import re

from utils.currency_utils import normalize_currency
from utils.date_utils import convert_date
from utils.amount_utils import convert_amount


def validate_invoice(invoice):

    invoice = invoice.copy()

    # -----------------------------
    # Invoice Number
    # -----------------------------
    number = invoice.get("invoice_number")

    if number:
        number = str(number).strip()
        number = re.sub(r"\s+", "", number)
        invoice["invoice_number"] = number

    # -----------------------------
    # Date
    # -----------------------------
    invoice["invoice_date"] = convert_date(
        invoice.get("invoice_date")
    )

    # -----------------------------
    # Currency
    # -----------------------------
    invoice["currency"] = normalize_currency(
        invoice.get("currency")
    )

    # -----------------------------
    # Amount Fields
    # -----------------------------
    amount_fields = [

        "subtotal",
        "discount",
        "cgst_amount",
        "sgst_amount",
        "igst_amount",
        "total_tax",
        "grand_total"

    ]

    for field in amount_fields:

        invoice[field] = convert_amount(
            invoice.get(field)
        )

    return invoice