import re


# ===================================================
# Helper Function
# ===================================================

def search_after_label(text, labels):

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    for i, line in enumerate(lines):

        for label in labels:

            if label.lower() in line.lower():

                # Value in same line
                if ":" in line:

                    value = line.split(":", 1)[1].strip()

                    if value:
                        return value

                # Value in next line
                if i + 1 < len(lines):

                    value = lines[i + 1].strip()

                    if value:
                        return value

    return None


# ===================================================
# Invoice Number
# ===================================================

def resolve_invoice_number(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("invoice_number"):
        return

    value = search_after_label(

        ocr_text,

        [

            "Invoice No",
            "Invoice Number",
            "Invoice #",
            "Tax Invoice No",
            "Bill No",
            "Document No"

        ]

    )

    if value:

        invoice["invoice_number"] = value


# ===================================================
# Invoice Date
# ===================================================

def resolve_invoice_date(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("invoice_date"):
        return

    value = search_after_label(

        ocr_text,

        [

            "Invoice Date",
            "Date"

        ]

    )

    if value:

        invoice["invoice_date"] = value


# ===================================================
# Purchase Order
# ===================================================

def resolve_purchase_order(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("purchase_order"):
        return

    value = search_after_label(

        ocr_text,

        [

            "PO No",
            "PO Number",
            "Purchase Order",
            "Purchase Order No"

        ]

    )

    if value:

        invoice["purchase_order"] = value


# ===================================================
# Discount
# ===================================================

def resolve_discount(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("discount"):
        return

    value = search_after_label(

        ocr_text,

        [

            "Discount"

        ]

    )

    if value:

        invoice["discount"] = value


# ===================================================
# CGST
# ===================================================

def resolve_cgst(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("cgst_amount"):
        return

    value = search_after_label(

        ocr_text,

        [

            "CGST",
            "CGST Amount"

        ]

    )

    if value:

        invoice["cgst_amount"] = value


# ===================================================
# SGST
# ===================================================

def resolve_sgst(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("sgst_amount"):
        return

    value = search_after_label(

        ocr_text,

        [

            "SGST",
            "SGST Amount"

        ]

    )

    if value:

        invoice["sgst_amount"] = value


# ===================================================
# IGST
# ===================================================

def resolve_igst(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("igst_amount"):
        return

    value = search_after_label(

        ocr_text,

        [

            "IGST",
            "IGST Amount"

        ]

    )

    if value:

        invoice["igst_amount"] = value


# ===================================================
# Total Tax
# ===================================================

def resolve_total_tax(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("total_tax"):
        return

    value = search_after_label(

        ocr_text,

        [

            "Total Tax",
            "Tax Amount"

        ]

    )

    if value:

        invoice["total_tax"] = value


# ===================================================
# Grand Total
# ===================================================

def resolve_grand_total(data, ocr_text):

    invoice = data.setdefault("invoice", {})

    if invoice.get("grand_total"):
        return

    value = search_after_label(

        ocr_text,

        [

            "Grand Total",
            "Net Amount",
            "Total Amount"

        ]

    )

    if value:

        invoice["grand_total"] = value


# ===================================================
# Vendor GST
# ===================================================

def resolve_vendor_gst(data, ocr_text):

    vendor = data.setdefault("vendor", {})

    if vendor.get("gst_number"):
        return

    value = search_after_label(

        ocr_text,

        [

            "GSTIN",
            "GST No",
            "GST Number",
            "Vendor GST",
            "Seller GST"

        ]

    )

    if value:

        vendor["gst_number"] = value


# ===================================================
# Buyer GST
# ===================================================

def resolve_buyer_gst(data, ocr_text):

    buyer = data.setdefault("buyer", {})

    if buyer.get("buyer_gst_number"):
        return

    value = search_after_label(

        ocr_text,

        [

            "Buyer GST",
            "Party GST",
            "Bill To GST",
            "Customer GST"

        ]

    )

    if value:

        buyer["buyer_gst_number"] = value


# ===================================================
# MAIN
# ===================================================

def resolve_fields(data, ocr_text):

    resolve_invoice_number(data, ocr_text)

    resolve_invoice_date(data, ocr_text)

    resolve_purchase_order(data, ocr_text)

    resolve_discount(data, ocr_text)

    resolve_cgst(data, ocr_text)

    resolve_sgst(data, ocr_text)

    resolve_igst(data, ocr_text)

    resolve_total_tax(data, ocr_text)

    resolve_grand_total(data, ocr_text)

    resolve_vendor_gst(data, ocr_text)

    resolve_buyer_gst(data, ocr_text)

    return data