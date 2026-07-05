from services.ocr_service import run_ocr, extract_missing_fields

image = "uploads/pdf_pages/page_1.png"   # or any invoice image

text = run_ocr(image)

print("========== OCR TEXT ==========")
print(text)

print("========== OCR EXTRACT ==========")

data = extract_missing_fields(text)

print(data)