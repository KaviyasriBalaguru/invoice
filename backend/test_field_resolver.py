from services.field_resolver_service import resolve_invoice_number

ocr_text = """
Invoice No : INV-2025-001

GSTIN : 29ABCDE1234F1Z5
"""

ai_data = {

    "invoice":{

        "invoice_number":None

    }

}

result = resolve_invoice_number(

    ai_data,

    ocr_text

)

print(result)