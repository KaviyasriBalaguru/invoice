from utils.amount_utils import convert_amount


def validate_items(items):

    validated = []

    for item in items:

        item = item.copy()

        fields = [

            "quantity",
            "unit_price",
            "discount_percentage",
            "discount_amount",
            "gst_percentage",
            "tax_amount",
            "total_price"

        ]

        for field in fields:

            item[field] = convert_amount(
                item.get(field)
            )

        # -------------------------
        # Cleanup
        # -------------------------

        if item.get("item_name"):
            item["item_name"] = item["item_name"].strip()

        if item.get("unit"):
            item["unit"] = item["unit"].strip()

        if item.get("hsn_sac"):
            item["hsn_sac"] = item["hsn_sac"].strip()

        # -------------------------
        # Item Number
        # -------------------------

        item_no = item.get("item_no")

        if item_no in ["", None]:
            item["item_no"] = None
        else:
            try:
                item["item_no"] = int(item_no)
            except:
                item["item_no"] = None

        validated.append(item)

    return validated