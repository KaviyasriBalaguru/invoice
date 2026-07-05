import fitz
import os
from PIL import Image


def pdf_to_images(pdf_path, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    pdf = fitz.open(pdf_path)

    image_paths = []

    for page_no in range(len(pdf)):

        page = pdf.load_page(page_no)

        # Reduced DPI (300 -> 180)
        pix = page.get_pixmap(dpi=150)

        image_path = os.path.join(
            output_folder,
            f"page_{page_no + 1}.png"
        )

        pix.save(image_path)

        # ----------------------------
        # Resize Image
        # ----------------------------
        image = Image.open(image_path)

        max_width = 900

        if image.width > max_width:

            ratio = max_width / image.width

            new_height = int(image.height * ratio)

            image = image.resize(
                (max_width, new_height),
                Image.LANCZOS
            )

            image.save(image_path)

        image_paths.append(image_path)

    pdf.close()

    return image_paths