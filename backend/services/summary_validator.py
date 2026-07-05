import re

from utils.amount_utils import convert_amount


# --------------------------------------------------
# Helper
# --------------------------------------------------

def find_amount(text, patterns):

    for pattern in patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:

            return convert_amount(match.group(1))

    return None


# --------------------------------------------------
# Summary Validator
# --------------------------------------------------

def validate_summary(invoice, ocr_text):

    invoice = invoice.copy()

    # -------------------------
    # Taxable Amount / Subtotal
    # -------------------------

    subtotal = find_amount(

        ocr_text,

        [

            r"Taxable\s*Amount\s*[:\-]?\s*₹?\s*([0-9,]+\.\d{0,2}|[0-9,]+)",

            r"Sub\s*Total\s*[:\-]?\s*₹?\s*([0-9,]+\.\d{0,2}|[0-9,]+)"

        ]

    )

    if subtotal is not None:

        invoice["subtotal"] = subtotal

    # -------------------------
    # CGST
    # -------------------------

    cgst = find_amount(

        ocr_text,

        [

            r"CGST.*?([0-9,]+\.\d{0,2}|[0-9,]+)"

        ]

    )

    if cgst is not None:

        invoice["cgst_amount"] = cgst

    # -------------------------
    # SGST
    # -------------------------

    sgst = find_amount(

        ocr_text,

        [

            r"SGST.*?([0-9,]+\.\d{0,2}|[0-9,]+)"

        ]

    )

    if sgst is not None:

        invoice["sgst_amount"] = sgst

    # -------------------------
    # IGST
    # -------------------------

    igst = find_amount(

        ocr_text,

        [

            r"IGST.*?([0-9,]+\.\d{0,2}|[0-9,]+)"

        ]

    )

    if igst is not None:

        invoice["igst_amount"] = igst

    # -------------------------
    # Total Tax
    # -------------------------

    total_tax = find_amount(

        ocr_text,

        [

            r"Tax\s*Amount\s*[:\-]?\s*₹?\s*([0-9,]+\.\d{0,2}|[0-9,]+)",

            r"Total\s*Tax\s*[:\-]?\s*₹?\s*([0-9,]+\.\d{0,2}|[0-9,]+)"

        ]

    )

    if total_tax is not None:

        invoice["total_tax"] = total_tax

    # -------------------------
    # Grand Total
    # -------------------------

    grand_total = find_amount(

        ocr_text,

        [

            r"Grand\s*Total\s*[:\-]?\s*₹?\s*([0-9,]+\.\d{0,2}|[0-9,]+)",

            r"Total\s*Amount\s*[:\-]?\s*₹?\s*([0-9,]+\.\d{0,2}|[0-9,]+)",

            r"Net\s*Amount\s*[:\-]?\s*₹?\s*([0-9,]+\.\d{0,2}|[0-9,]+)"

        ]

    )

    if grand_total is not None:

        invoice["grand_total"] = grand_total

    return invoice