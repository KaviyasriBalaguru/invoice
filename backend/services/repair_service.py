import re


def needs_ocr(data):

    missing_fields = []

    invoice = data.get("invoice", {})
    vendor = data.get("vendor", {})
    buyer = data.get("buyer", {})

    # -------------------------
    # Invoice Number
    # -------------------------

    invoice_number = invoice.get("invoice_number")

    if invoice_number is None or str(invoice_number).strip() == "":
        missing_fields.append("invoice.invoice_number")

    else:

        text = str(invoice_number).upper()

        invalid_values = [

            "SR",
            "SR.",
            "SNO",
            "S.NO",
            "SL",
            "SL.",
            "SERIAL"

        ]

        if text in invalid_values:
            missing_fields.append("invoice.invoice_number")

    # -------------------------
    # Vendor GST
    # -------------------------

    vendor_gst = vendor.get("gst_number")

    if vendor_gst is None or str(vendor_gst).strip() == "":
        missing_fields.append("vendor.gst_number")

    # -------------------------
    # Buyer GST
    # -------------------------

    buyer_gst = buyer.get("buyer_gst_number")

    if buyer_gst is None or str(buyer_gst).strip() == "":
        missing_fields.append("buyer.buyer_gst_number")

    # -------------------------
    # Purchase Order
    # -------------------------

    purchase_order = invoice.get("purchase_order")

    if purchase_order is None or str(purchase_order).strip() == "":
        missing_fields.append("invoice.purchase_order")

    # -------------------------
    # CGST
    # -------------------------

    if invoice.get("cgst_amount") in [None, ""]:
        missing_fields.append("invoice.cgst_amount")

    # -------------------------
    # SGST
    # -------------------------

    if invoice.get("sgst_amount") in [None, ""]:
        missing_fields.append("invoice.sgst_amount")

    # -------------------------
    # IGST
    # -------------------------

    if invoice.get("igst_amount") in [None, ""]:
        missing_fields.append("invoice.igst_amount")

    # -------------------------
    # Total Tax
    # -------------------------

    if invoice.get("total_tax") in [None, ""]:
        missing_fields.append("invoice.total_tax")

    return {

        "needs_ocr": len(missing_fields) > 0,

        "missing_fields": missing_fields

    }