from datetime import datetime


def convert_date(date_string):

    if not date_string:
        return None

    date_string = str(date_string).strip()

    formats = [

        "%d/%m/%Y",
        "%d-%m-%Y",
        "%Y-%m-%d",
        "%d.%m.%Y",
        "%d %b %Y",
        "%d %B %Y",
        "%m/%d/%Y",

        # Newly Added
        "%d-%b-%Y",      # 17-Oct-2024
        "%d-%B-%Y",      # 17-October-2024
        "%d/%b/%Y",      # 17/Oct/2024
        "%d/%B/%Y",      # 17/October/2024
        "%b %d %Y",      # Oct 17 2024
        "%B %d %Y",      # October 17 2024

    ]

    for fmt in formats:

        try:

            return datetime.strptime(
                date_string,
                fmt
            ).strftime("%Y-%m-%d")

        except:

            pass

    return None
