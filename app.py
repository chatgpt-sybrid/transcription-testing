from fastapi import FastAPI, UploadFile, File, HTTPException
import os
import tempfile
import re
from fastapi.responses import FileResponse

app = FastAPI()

# Directory where we will store transcripts
TRANSCRIPT_DIR = "transcripts"

# Ensure the transcripts directory exists
os.makedirs(TRANSCRIPT_DIR, exist_ok=True)

# Root endpoint to avoid 404 when accessing / (index page)
@app.get("/")
def read_root():
    return {"message": "Welcome to the transcription API!"}

@app.post("/transcribe/")
async def transcribe_audio(file: UploadFile = File(...)):
    # This endpoint is a placeholder since the transcription logic is removed.
    raise HTTPException(status_code=501, detail="Transcription service is not implemented.")

@app.get("/download/{file_name}")
async def download_file(file_name: str):
    # Serve the file for download
    file_path = os.path.join(TRANSCRIPT_DIR, file_name)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, media_type='text/plain')

# Run the server with uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)