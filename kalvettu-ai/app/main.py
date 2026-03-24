from fastapi import FastAPI, UploadFile, File
import easyocr
import shutil

app = FastAPI()

reader = easyocr.Reader(['en'], gpu=False)  # Tamil OCR

@app.get("/")
def home():
    return {"message": "Kalvettu AI Running"}

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    
    file_path = f"temp_{file.filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = reader.readtext(file_path)
    extracted_text = " ".join([res[1] for res in result])

    return {
        "extracted_text": extracted_text,
        "translated_text": "Translation coming soon"
    }