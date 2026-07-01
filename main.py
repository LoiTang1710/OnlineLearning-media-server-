import os
import time
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="QLCamp Media Server")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
    
)

UPLOAD_DIR = "storage/images"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory="storage"), name="static")

@app.post("/upload/image/")
async def upload_image(file: UploadFile = File(...)):
    allowed_extensions = [".jpg", ".png", ".jpeg", ".webp"]
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in allowed_extensions: 
        raise HTTPException(status_code=400, detail="Định dạng không hợp lệ")
    
    # time.time() dùng để lấy timestamp
    # file.filename là biến có sẵn trong UploadFile
    unique_filename = f"{int(time.time())}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Không thể ghi file, {str(e)}")
    
    relative_url = f"/static/images/{unique_filename}"
    return {
        "success": True,
        "path": relative_url
    }