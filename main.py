from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

SAVE_DIR = "recordings"
os.makedirs(SAVE_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory="static", html=True), name="static")


@app.get("/")
def index():
    return FileResponse("static/index.html")


@app.post("/upload")
async def upload_audio(
    voice_id: str = Form(...),
    file: UploadFile = File(...)
):
    filepath = os.path.join(SAVE_DIR, f"{voice_id}.wav")

    with open(filepath, "wb") as f:
        f.write(await file.read())

    return {
        "message": "ok",
        "download_url": f"/download/{voice_id}.wav"
    }


@app.get("/download/{filename}")
def download(filename: str):
    path = os.path.join(SAVE_DIR, filename)
    return FileResponse(path, media_type="audio/wav", filename=filename)