from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os

from services.ai_service import extract_invoice
from services.validation_service import validate_data
from services.database_service import save_invoice
from services.pdf_services import pdf_to_images
from services.confidence_service import calculate_confidence
from services.duplicate_service import is_duplicate_invoice
from services.repair_service import needs_ocr
from services.ocr_service import run_ocr
from utils.json_utils import parse_json
from services.summary_validator import validate_summary
from services.field_resolver_service import resolve_fields

upload_bp = Blueprint("upload", __name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs("uploads/pdf_pages", exist_ok=True)


@upload_bp.route("/upload", methods=["POST"])
def upload_invoice():

    print("========== Upload API Hit ==========")

    if "invoice" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["invoice"]

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    filename = secure_filename(file.filename)

    filepath = os.path.join(UPLOAD_FOLDER, filename)

    file.save(filepath)

    try:

        # ---------------------------------
        # PDF Support
        # ---------------------------------

        extension = os.path.splitext(filename)[1].lower()

        if extension == ".pdf":

            print("PDF Detected")

            images = pdf_to_images(
                filepath,
                "uploads/pdf_pages"
            )

            filepath = images[0]

            print("Converted PDF ->", filepath)

        # ---------------------------------
        # AI Extraction
        # ---------------------------------

        print("Calling AI Service...")

        ai_result = extract_invoice(filepath)

        print("\n========== RAW AI OUTPUT ==========\n")
        print(ai_result)
        print("\n========== END ==========\n")

        # ---------------------------------
        # JSON Parse
        # ---------------------------------

        ai_result = parse_json(ai_result)

        # ---------------------------------
        # Validation
        # ---------------------------------

        print("Validation Started...")

        validated_data = validate_data(ai_result)

        # ---------------------------------
        # Repair Engine
        # ---------------------------------

        repair = needs_ocr(validated_data)

        print("\n========== REPAIR ENGINE ==========")
        print(repair)
        print("===================================\n")

        # ---------------------------------
        # OCR Repair
        # ---------------------------------

        if repair["needs_ocr"]:

            print("Running OCR Repair...")

           
            ocr_text = run_ocr(filepath)

            print("\n========== OCR TEXT ==========\n")
            print(ocr_text)
            print("\n==============================\n")

            validated_data = resolve_fields(
                validated_data,
                ocr_text
            )
            validated_data["invoice"] = validate_summary(

                validated_data["invoice"],
                ocr_text

            )

            print("\n========== AFTER FIELD RESOLVER ==========\n")
            print(validated_data)
            print("\n==========================================\n")
        # ---------------------------------
        # Confidence
        # ---------------------------------

        confidence = calculate_confidence(validated_data)

        # ---------------------------------
        # Duplicate Check
        # ---------------------------------

        print("Checking Duplicate Invoice...")

        duplicate = is_duplicate_invoice(

            validated_data["invoice"],
            validated_data["vendor"]

        )

        if duplicate:

            return jsonify({

                "status": "duplicate",

                "message": "Invoice already exists in database.",

                "confidence": confidence,

                "data": validated_data

            })

        # ---------------------------------
        # Database
        # ---------------------------------

        print("Saving to Database...")

        db_result = save_invoice(validated_data)

        return jsonify({

            "status": "success",

            "database": db_result,

            "confidence": confidence,

            "data": validated_data

        })

    except Exception as e:

        print("ERROR:", e)

        return jsonify({

            "status": "error",

            "message": str(e)

        }), 500