from services.pdf_services import pdf_to_images

images = pdf_to_images(

    "uploads/invoice.pdf",

    "uploads/pdf_pages"

)

print(images)