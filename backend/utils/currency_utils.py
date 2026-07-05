def normalize_currency(currency):

    if not currency:
        return None

    currency = currency.strip().upper()

    mapping = {

        "₹": "INR",
        "RS": "INR",
        "INR": "INR",

        "$": "USD",
        "USD": "USD",

        "RM": "MYR",
        "MYR": "MYR",

        "AED": "AED",

        "SAR": "SAR",

        "EUR": "EUR",

        "GBP": "GBP",

        "SGD": "SGD"

    }

    return mapping.get(currency, currency)