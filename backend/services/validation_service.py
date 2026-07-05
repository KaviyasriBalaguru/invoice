from validation.invoice_validator import validate_invoice
from validation.vendor_validator import validate_vendor
from validation.buyer_validator import validate_buyer
from validation.item_validator import validate_items


def validate_data(data):

    return {

        "invoice": validate_invoice(data["invoice"]),

        "vendor": validate_vendor(data["vendor"]),

        "buyer": validate_buyer(data["buyer"]),

        "items": validate_items(data["items"])

    }