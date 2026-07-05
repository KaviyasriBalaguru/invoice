import re


def validate_vendor(vendor):

    vendor = vendor.copy()

    # -------------------------
    # Company Name
    # -------------------------

    company = vendor.get("company_name")

    if company:
        vendor["company_name"] = company.strip()

    # -------------------------
    # GST Number
    # -------------------------

    gst = vendor.get("gst_number")

    if gst:

        gst = gst.strip()

        # Reject GST %
        if "%" in gst:
            gst = None

        elif "GST" in gst.upper() and len(gst) < 12:
            gst = None

        vendor["gst_number"] = gst

    # -------------------------
    # Phone
    # -------------------------

    phone = vendor.get("phone")

    if phone:

        phone = phone.replace("TEL", "")
        phone = phone.replace(":", "")
        phone = phone.strip()

        vendor["phone"] = phone

    # -------------------------
    # Email
    # -------------------------

    email = vendor.get("email")

    if email:
        vendor["email"] = email.strip().lower()

    # -------------------------
    # Address
    # -------------------------

    address = vendor.get("address")

    if address:

        address = re.sub(r"\s+", " ", address)

        vendor["address"] = address.strip()

    return vendor