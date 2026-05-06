from fastapi import FastAPI, UploadFile, File
import os, shutil, uuid, json

app = FastAPI()

UPLOAD_DIR = "uploads"
JOB_DIR = "jobs"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(JOB_DIR, exist_ok=True)

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    job_id = str(uuid.uuid4())
    file_path = f"{UPLOAD_DIR}/{job_id}.mp3"

    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    job_file = f"{JOB_DIR}/{job_id}.json"

    with open(job_file, "w") as f:
        json.dump({"status": "queued", "progress": 0}, f)

    return {"job_id": job_id}


@app.get("/status/{job_id}")
def status(job_id: str):
    try:
        with open(f"{JOB_DIR}/{job_id}.json") as f:
            return json.load(f)
    except:
        return {"error": "not found"}

from fastapi.responses import FileResponse

@app.get("/download/{job_id}")
def download(job_id: str):
    path = f"separated/htdemucs/{job_id}/vocals.wav"
    if os.path.exists(path):
        return FileResponse(path)
    return {"error": "not ready"}