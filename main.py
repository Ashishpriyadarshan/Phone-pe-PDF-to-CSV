from fastapi import FastAPI, UploadFile, File
from extract_text import extract_text_from_pdf
from parse_text import parse_transaction_text
import os
import uuid

app = FastAPI()

@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    temp_pdf_path = f"temp_{uuid.uuid4()}.pdf"
    with open(temp_pdf_path, "wb") as f:
        f.write(await file.read())

    # Convert PDF to text
    text_file_path = temp_pdf_path.replace(".pdf", ".txt")
    extract_text_from_pdf(temp_pdf_path, text_file_path)

    # Parse text to JSON
    transactions = parse_transaction_text(text_file_path)

    # Clean up temp files
    os.remove(temp_pdf_path)
    os.remove(text_file_path)

    return {"status": "success", "data": transactions}
