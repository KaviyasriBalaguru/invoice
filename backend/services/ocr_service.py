import re
from paddleocr import PaddleOCR

# Initialize only once
ocr = PaddleOCR(
    use_angle_cls=True,
    lang="en"
)


def run_ocr(image_path):

    result = ocr.ocr(image_path, cls=True)

    text = ""

    for page in result:

        if page is None:
            continue

        for line in page:

            if line is None:
                continue

            text += line[1][0] + "\n"

    return text

def extract_missing_fields(text):

    output = {}

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    # --------------------------------------------------
    # Invoice Number
    # --------------------------------------------------

    invoice_patterns = [

        r"Invoice\s*No\.?\s*[:\-]?\s*([A-Za-z0-9\-\/]+)",
        r"Invoice\s*Number\s*[:\-]?\s*([A-Za-z0-9\-\/]+)",
        r"Invoice\s*#\s*[:\-]?\s*([A-Za-z0-9\-\/]+)",
        r"Tax\s*Invoice\s*No\.?\s*[:\-]?\s*([A-Za-z0-9\-\/]+)",
        r"Bill\s*No\.?\s*[:\-]?\s*([A-Za-z0-9\-\/]+)"

    ]

    for pattern in invoice_patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:

            output["invoice_number"] = match.group(1).strip()

            break

    # --------------------------------------------------
    # GST Numbers
    # --------------------------------------------------

    gst_regex = r"\b\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]\b"

    gst_matches = re.findall(gst_regex, text)

    if gst_matches:

        output["vendor_gst"] = gst_matches[0]

        if len(gst_matches) > 1:

            output["buyer_gst"] = gst_matches[1]
    
    # --------------------------------------------------
    # Purchase Order
    # --------------------------------------------------

    po_patterns = [

        r"PO\s*No\.?\s*[:\-]?\s*([A-Za-z0-9\-\/]+)",
        r"Purchase\s*Order\s*No\.?\s*[:\-]?\s*([A-Za-z0-9\-\/]+)"

    ]

    for pattern in po_patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:

            output["purchase_order"] = match.group(1).strip()

            break
    # --------------------------------------------------
    # CGST
    # --------------------------------------------------

    match = re.search(

        r"CGST.*?(?:Rs\.?\s*)?([0-9,]+\.\d{2})",

        text,

        re.IGNORECASE

    )

    if match:

        output["cgst_amount"] = match.group(1)
        
    # --------------------------------------------------
    # SGST
    # --------------------------------------------------

    match = re.search(

        r"SGST.*?(?:Rs\.?\s*)?([0-9,]+\.\d{2})",

        text,

        re.IGNORECASE

    )

    if match:

        output["sgst_amount"] = match.group(1)
    # --------------------------------------------------
    # IGST
    # --------------------------------------------------

    match = re.search(

        r"IGST.*?(?:Rs\.?\s*)?([0-9,]+\.\d{2})",

        text,

        re.IGNORECASE

    )

    if match:

        output["igst_amount"] = match.group(1)
    # --------------------------------------------------
    # Total Tax
    # --------------------------------------------------

    tax_patterns = [

        r"Total\s*Tax\s*[:\-]?\s*Rs\.?\s*([0-9,]+\.\d{2})",

        r"Tax\s*Amount\s*[:\-]?\s*Rs\.?\s*([0-9,]+\.\d{2})"

    ]

    for pattern in tax_patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:

            output["total_tax"] = match.group(1)

            break
    # --------------------------------------------------
    # Discount Amount
    # --------------------------------------------------

    match = re.search(

        r"Discount.*?([0-9,]+\.\d{2})",

        text,

        re.IGNORECASE

    )

    if match:

        output["discount_amount"] = match.group(1)

    return output