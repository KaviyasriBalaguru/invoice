import re


COMPANY_WORDS = [

    "PVT",
    "PRIVATE",
    "LIMITED",
    "LTD",
    "TRADERS",
    "ENTERPRISE",
    "ENTERPRISES",
    "INDUSTRIES",
    "INDUSTRIAL",
    "COMPANY",
    "TECHNOLOGIES",
    "SYSTEMS"

]


def validate_buyer(buyer):

    buyer = buyer.copy()

    company = buyer.get("company_name")

    contact = buyer.get("contact_person")

    # -------------------------
    # Company Cleanup
    # -------------------------

    if company:
        buyer["company_name"] = company.strip()

    # -------------------------
    # Contact Cleanup
    # -------------------------

    if contact:

        contact = contact.strip()

        upper = contact.upper()

        if any(word in upper for word in COMPANY_WORDS):

            if not company:

                buyer["company_name"] = contact

            buyer["contact_person"] = None

        else:

            buyer["contact_person"] = contact

    # -------------------------
    # Address
    # -------------------------

    address = buyer.get("address")

    if address:

        address = re.sub(r"\s+", " ", address)

        buyer["address"] = address.strip()

    # -------------------------
    # Phone
    # -------------------------

    phone = buyer.get("phone")

    if phone:

        phone = phone.replace("TEL", "")
        phone = phone.replace(":", "")

        buyer["phone"] = phone.strip()

    # -------------------------
    # Email
    # -------------------------

    email = buyer.get("email")

    if email:
        buyer["email"] = email.strip().lower()

    return buyer