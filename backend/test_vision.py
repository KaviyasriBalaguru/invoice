import ollama

response = ollama.chat(
    model="qwen2.5vl:3b",
    messages=[
        {
            "role": "user",
            "content": "What is in this image?",
            "images": ["uploads/INVOICE.png"]   
        }
    ]
)
print("HI")
print(response["message"]["content"])