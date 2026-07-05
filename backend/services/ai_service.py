import ollama
from config import MODEL_NAME
from prompts.master_prompt import PROMPT


def extract_invoice(image_path):

    print("\n========== AI Extraction Started ==========\n")

    response = ollama.chat(

        model=MODEL_NAME,

        messages=[
            {
                "role": "user",
                "content": PROMPT,
                "images": [image_path]
            }
        ],

        options={
            "temperature": 0
        }

    )
    print(response)

    print("\n========== AI Extraction Completed ==========\n")

    return response["message"]["content"]