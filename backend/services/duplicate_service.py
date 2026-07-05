from database.db_connection import get_connection


def is_duplicate_invoice(invoice, vendor):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            i.invoice_id
        FROM invoices i
        INNER JOIN vendors v
            ON i.invoice_id = v.invoice_id
        WHERE

            i.invoice_number = %s

            AND i.invoice_date = %s

            AND LOWER(v.company_name) = LOWER(%s)

        LIMIT 1
        """

        cursor.execute(

            query,

            (

                invoice.get("invoice_number"),

                invoice.get("invoice_date"),

                vendor.get("company_name")

            )

        )

        result = cursor.fetchone()

        return result is not None

    finally:

        cursor.close()
        connection.close()