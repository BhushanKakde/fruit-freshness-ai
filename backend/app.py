from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import shutil, os
from utils.predict import predict_from_path, predict_from_bytes

app = FastAPI(title="Fruit & Veggie AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
async def root():
    return {"message": "Fruit & Veggie AI backend running."}

@app.post("/predict/upload")
async def predict_upload(file: UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    result = predict_from_path(file_path)
    return result

@app.post("/predict/bytes")
async def predict_bytes(file: UploadFile = File(...)):
    content = await file.read()
    result = predict_from_bytes(content)
    return result
