
from fastapi import FastAPI, UploadFile, File
import io 
from PyPDF2 import PdfReader 

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "E-Commerce AI Assistant API is running"
    }

@app.post("/process-document") 
async def process_document( file: UploadFile = File(...)): 
 
    contents = await file.read() 
 
    reader = PdfReader( 
        io.BytesIO(contents) 
    ) 
 
    text = "" 
 
    for page in reader.pages: 
 
        page_text = page.extract_text() 
        if page_text: 
            text += page_text 

    return { 
        "file": file.filename, 
        "text": text, 
        "message": "Document processed successfully" 
    }

