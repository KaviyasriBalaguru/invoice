from database.db_connection import get_connection
from utils.date_utils import convert_date
from utils.amount_utils import convert_amount


def save_invoice(data):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        # -------------------------
        # Invoice
        # -------------------------

        invoice = data.get("invoice", {}).copy()

        invoice["invoice_date"] = convert_date(invoice.get("invoice_date"))

        invoice["subtotal"] = convert_amount(invoice.get("subtotal"))
        invoice["discount"] = convert_amount(invoice.get("discount"))
        invoice["cgst_amount"] = convert_amount(invoice.get("cgst_amount"))
        invoice["sgst_amount"] = convert_amount(invoice.get("sgst_amount"))
        invoice["igst_amount"] = convert_amount(invoice.get("igst_amount"))
        invoice["total_tax"] = convert_amount(invoice.get("total_tax"))
        invoice["grand_total"] = convert_amount(invoice.get("grand_total"))

        invoice_query = """
        INSERT INTO invoices
        (
            invoice_number,
            invoice_date,
            currency,
            purchase_order,
            subtotal,
            discount,
            cgst_amount,
            sgst_amount,
            igst_amount,
            total_tax,
            grand_total
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(invoice_query, (

            invoice.get("invoice_number"),
            invoice.get("invoice_date"),
            invoice.get("currency"),
            invoice.get("purchase_order"),
            invoice.get("subtotal"),
            invoice.get("discount"),
            invoice.get("cgst_amount"),
            invoice.get("sgst_amount"),
            invoice.get("igst_amount"),
            invoice.get("total_tax"),
            invoice.get("grand_total")

        ))

        invoice_id = cursor.lastrowid

        # -------------------------
        # Vendor
        # -------------------------

        vendor = data.get("vendor", {}).copy()

        vendor_query = """
        INSERT INTO vendors
        (
            invoice_id,
            company_name,
            gst_number,
            address,
            state,
            state_code,
            phone,
            email
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(vendor_query, (

            invoice_id,
            vendor.get("company_name"),
            vendor.get("gst_number"),
            vendor.get("address"),
            vendor.get("state"),
            vendor.get("state_code"),
            vendor.get("phone"),
            vendor.get("email")

        ))

        # -------------------------
        # Buyer
        # -------------------------

        buyer = data.get("buyer", {}).copy()

        buyer_query = """
        INSERT INTO buyers
        (
            invoice_id,
            company_name,
            buyer_gst_number,
            address,
            state,
            state_code,
            phone,
            email
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(buyer_query, (

            invoice_id,
            buyer.get("company_name"),
            buyer.get("buyer_gst_number"),
            buyer.get("address"),
            buyer.get("state"),
            buyer.get("state_code"),
            buyer.get("phone"),
            buyer.get("email")

        ))

        # -------------------------
        # Invoice Items
        # -------------------------

        item_query = """
        INSERT INTO invoice_items
        (
            invoice_id,
            item_no,
            item_name,
            hsn_sac,
            quantity,
            unit,
            unit_price,
            discount_percentage,
            discount_amount,
            gst_percentage,
            tax_amount,
            total_price
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        for item in data.get("items", []):

            item = item.copy()

            # Item Number
            item_no = item.get("item_no")

            if item_no in ["", None]:
                item["item_no"] = None
            else:
                try:
                    item["item_no"] = int(item_no)
                except:
                    item["item_no"] = None

            # Amount Conversion
            item["quantity"] = convert_amount(item.get("quantity"))
            item["unit_price"] = convert_amount(item.get("unit_price"))
            item["discount_percentage"] = convert_amount(item.get("discount_percentage"))
            item["discount_amount"] = convert_amount(item.get("discount_amount"))
            item["gst_percentage"] = convert_amount(item.get("gst_percentage"))
            item["tax_amount"] = convert_amount(item.get("tax_amount"))
            item["total_price"] = convert_amount(item.get("total_price"))

            cursor.execute(item_query, (

                invoice_id,
                item.get("item_no"),
                item.get("item_name"),
                item.get("hsn_sac"),
                item.get("quantity"),
                item.get("unit"),
                item.get("unit_price"),
                item.get("discount_percentage"),
                item.get("discount_amount"),
                item.get("gst_percentage"),
                item.get("tax_amount"),
                item.get("total_price")

            ))

        print("Before Commit")

        connection.commit()

        print("After Commit")

        return {
            "success": True,
            "invoice_id": invoice_id
        }

    except Exception as e:

        connection.rollback()

        return {
            "success": False,
            "error": str(e)
        }

    finally:

        cursor.close()
        connection.close()