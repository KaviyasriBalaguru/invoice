REQUIRED_FIELDS = {
    "invoice": [
        "invoice_number",
        "invoice_date",
        "grand_total"
    ],
    "vendor": [
        "company_name"
    ],
    "buyer": [
        "company_name"
    ]
}


def validate_required_fields(data):

    errors = []
    warnings = []

    # Invoice Validation
    invoice = data.get("invoice", {})

    for field in REQUIRED_FIELDS["invoice"]:
        if invoice.get(field) in [None, "", "null"]:
            errors.append({
                "code": "INV001",
                "field": field,
                "message": f"{field} is required"
            })

    # Vendor Validation
    vendor = data.get("vendor", {})

    for field in REQUIRED_FIELDS["vendor"]:
        if vendor.get(field) in [None, "", "null"]:
            errors.append({
                "code": "VEN001",
                "field": field,
                "message": f"{field} is required"
            })

    # Buyer Validation
    buyer = data.get("buyer", {})

    for field in REQUIRED_FIELDS["buyer"]:
        if buyer.get(field) in [None, "", "null"]:
            warnings.append({
                "code": "BUY001",
                "field": field,
                "message": f"{field} is missing"
            })

    # Items Validation
    items = data.get("items", [])

    if len(items) == 0:
        errors.append({
            "code": "ITM001",
            "field": "items",
            "message": "No invoice items found"
        })

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings
    }