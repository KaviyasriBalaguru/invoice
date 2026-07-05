import re


def field_confidence(value, field_type="text"):

    if value is None:
        return 0

    if isinstance(value, str):

        value = value.strip()

        if value == "":
            return 0

    # -------------------------
    # Invoice Number
    # -------------------------

    if field_type == "invoice_number":

        if len(str(value)) >= 4:
            return 99

        return 70

    # -------------------------
    # GST Number
    # -------------------------

    if field_type == "gst":

        text = str(value).strip()

        gst_pattern = r"^\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]$"

        if re.match(gst_pattern, text):
            return 99

        return 60

    # -------------------------
    # Phone
    # -------------------------

    if field_type == "phone":

        digits = re.sub(r"\D", "", str(value))

        if len(digits) >= 8:
            return 95

        return 50

    # -------------------------
    # Email
    # -------------------------

    if field_type == "email":

        if "@" in str(value):
            return 99

        return 40

    # -------------------------
    # Amount
    # -------------------------

    if field_type == "amount":

        return 98

    return 95


def calculate_confidence(data):

    invoice = data.get("invoice", {})
    vendor = data.get("vendor", {})
    buyer = data.get("buyer", {})

    confidence = {

        "invoice": {

            "invoice_number": field_confidence(
                invoice.get("invoice_number"),
                "invoice_number"
            ),

            "invoice_date": field_confidence(
                invoice.get("invoice_date")
            ),

            "purchase_order": field_confidence(
                invoice.get("purchase_order")
            ),

            "subtotal": field_confidence(
                invoice.get("subtotal"),
                "amount"
            ),

            "discount": field_confidence(
                invoice.get("discount"),
                "amount"
            ),

            "cgst_amount": field_confidence(
                invoice.get("cgst_amount"),
                "amount"
            ),

            "sgst_amount": field_confidence(
                invoice.get("sgst_amount"),
                "amount"
            ),

            "igst_amount": field_confidence(
                invoice.get("igst_amount"),
                "amount"
            ),

            "total_tax": field_confidence(
                invoice.get("total_tax"),
                "amount"
            ),

            "grand_total": field_confidence(
                invoice.get("grand_total"),
                "amount"
            )

        },

        "vendor": {

            "company_name": field_confidence(
                vendor.get("company_name")
            ),

            "gst_number": field_confidence(
                vendor.get("gst_number"),
                "gst"
            ),

            "phone": field_confidence(
                vendor.get("phone"),
                "phone"
            ),

            "email": field_confidence(
                vendor.get("email"),
                "email"
            )

        },

        "buyer": {

            "company_name": field_confidence(
                buyer.get("company_name")
            ),

            "buyer_gst_number": field_confidence(
                buyer.get("buyer_gst_number"),
                "gst"
            ),

            "phone": field_confidence(
                buyer.get("phone"),
                "phone"
            ),

            "email": field_confidence(
                buyer.get("email"),
                "email"
            )

        }

    }

    return confidence