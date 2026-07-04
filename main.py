import os
import uuid
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="Lightweight File Sharing API",
    description="A FastAPI backend for quick, lightweight file sharing with direct access URLs.",
    version="1.0.0"
)

# Enable CORS for external frontend or AI agent access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure upload directory (supports cloud container /tmp or local uploads/)
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Serve static files for frontend UI if available
STATIC_DIR = Path(__file__).parent / "static"
if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/", response_class=HTMLResponse)
async def read_index():
    index_path = STATIC_DIR / "index.html"
    if index_path.exists():
        return HTMLResponse(content=index_path.read_text(encoding="utf-8"))
    return HTMLResponse(
        content="""
        <html>
            <head><title>FastAPI File Sharing</title></head>
            <body>
                <h2>FastAPI File Sharing API is running.</h2>
                <p>Upload files via <code>POST /upload</code> or access files via <code>GET /files/{filename}</code>.</p>
            </body>
        </html>
        """
    )


@app.post("/upload")
async def upload_file(request: Request, file: UploadFile = File(...)):
    try:
        # Extract original file extension
        original_name = file.filename or "file"
        file_ext = os.path.splitext(original_name)[1]
        
        # Generate unique UUID string for filename
        unique_filename = f"{uuid.uuid4().hex}{file_ext}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        
        # Save file to disk
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)
        
        # Construct direct raw URL
        base_url = str(request.base_url).rstrip("/")
        file_url = f"{base_url}/files/{unique_filename}"
        
        return {
            "success": True,
            "filename": unique_filename,
            "original_name": original_name,
            "url": file_url,
            "size": len(content)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")


@app.get("/files/{filename}")
async def get_file(filename: str):
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    # Path traversal validation
    safe_path = os.path.abspath(file_path)
    upload_abs = os.path.abspath(UPLOAD_DIR)
    
    if not safe_path.startswith(upload_abs) or not os.path.exists(safe_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(path=safe_path, filename=filename)
