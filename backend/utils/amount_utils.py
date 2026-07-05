import re


def convert_amount(value):

    if value is None:
        return None

    value = str(value).strip()

    if value == "":
        return None

    value = value.replace(",", "")

    match = re.search(r"\d+(\.\d+)?", value)

    if match:

        try:
            return float(match.group())

        except:
            return None

    return None