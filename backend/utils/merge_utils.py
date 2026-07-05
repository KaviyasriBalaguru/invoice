def merge_ai_ocr(ai_data, ocr_data):

    # -------------------------
    # Vendor GST
    # -------------------------

    if (
        ai_data["vendor"].get("gst_number") in [None, ""]
        and ocr_data.get("vendor_gst")
    ):

        ai_data["vendor"]["gst_number"] = ocr_data["vendor_gst"]

    # -------------------------
    # Invoice Number
    # -------------------------

    invalid_invoice = [

        None,
        "",
        "SR",
        "SR.",
        "SNO",
        "S.NO",
        "SERIAL"

    ]

    invoice_number = ai_data["invoice"].get("invoice_number")

    if (
        str(invoice_number).upper() in invalid_invoice
        and ocr_data.get("invoice_number")
    ):

        ai_data["invoice"]["invoice_number"] = ocr_data["invoice_number"]

    # -------------------------
    # Buyer Company
    # -------------------------

    if (
        ai_data["buyer"].get("company_name") in [None, ""]
        and ocr_data.get("buyer_company")
    ):

        ai_data["buyer"]["company_name"] = ocr_data["buyer_company"]

    # -------------------------
    # Buyer GST
    # -------------------------

    if (
        ai_data["buyer"].get("buyer_gst_number") in [None, ""]
        and ocr_data.get("buyer_gst")
    ):

        ai_data["buyer"]["buyer_gst_number"] = ocr_data["buyer_gst"]
    # Vendor Company

    if (
        ai_data["vendor"].get("company_name") in [None, ""]
        and ocr_data.get("vendor_company")
    ):

        ai_data["vendor"]["company_name"] = ocr_data["vendor_company"]


    # Buyer Company

    if (
        ai_data["buyer"].get("company_name") in [None, ""]
        and ocr_data.get("buyer_company")
    ):

        ai_data["buyer"]["company_name"] = ocr_data["buyer_company"]

    return ai_data