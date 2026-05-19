from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    try:
        status = "Connected to ChromaDB"
    except Exception as e:
        status = f"Failed to connect: {e}"

    return {
        "message": "FastAPI is running.",
        "status": status
    }
    

@app.post("/api/v1/ingest")
async def ingest_file(file: UploadFile = File(...)):
    file_bytes = await file.read()


    text_content = file_bytes.decode("utf-8")

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "character_count": len(text_content),
        "preview": text_content[:100]
    }


@app.get("/menu")
def get_menu():
    return {
        "appetizers": ["chicharong bulaklak"],
        "main_courses": ["adobo with fried rice"],
        "desserts": ["ice cream", "sorbetes"],
    }