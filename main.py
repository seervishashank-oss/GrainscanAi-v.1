from fastapi import FastAPI, Request, UploadFile, File, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from typing import Optional
import shutil, uuid, json, os
from backend.analyzer import analyze_image
from backend.lot_analyzer import analyze_lot
from backend.knowledge import get_knowledge, investigate, storage_advice
from backend.climate import climate_assessment
from database.database import init_db, save_analysis, list_history, get_analysis
from backend.report import create_pdf

BASE = Path(__file__).resolve().parent
UPLOADS = BASE / "uploads"
REPORTS = BASE / "reports"
UPLOADS.mkdir(exist_ok=True)
REPORTS.mkdir(exist_ok=True)

app = FastAPI(title="GrainScan AI", version="1.0.0")
app.mount("/static", StaticFiles(directory=str(BASE / "frontend")), name="static")
templates = Jinja2Templates(directory=str(BASE / "frontend"))

@app.on_event("startup")
def startup():
    init_db()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

async def store_upload(upload: UploadFile) -> Path:
    if not upload.content_type or not upload.content_type.startswith("image/"):
        raise HTTPException(400, "Please upload an image file.")
    suffix = Path(upload.filename or "grain.jpg").suffix.lower()
    if suffix not in [".jpg", ".jpeg", ".png", ".webp", ".bmp"]:
        suffix = ".jpg"
    dest = UPLOADS / f"{uuid.uuid4().hex}{suffix}"
    data = await upload.read()
    if len(data) > 12 * 1024 * 1024:
        raise HTTPException(413, "Image must be smaller than 12 MB.")
    dest.write_bytes(data)
    return dest

@app.post("/api/analyze")
async def standard_scan(
    image: UploadFile = File(...),
    grain: str = Form("Unknown"),
    temperature: Optional[float] = Form(None),
    humidity: Optional[float] = Form(None),
    location: str = Form("")
):
    path = await store_upload(image)
    result = analyze_image(path, grain)
    result["environment"] = climate_assessment(temperature, humidity, grain)
    result["storage"] = storage_advice(grain, result["visual_quality"], result["environment"])
    result["location"] = location
    result["image_name"] = image.filename
    record_id = save_analysis(grain, "standard", result)
    result["id"] = record_id
    return JSONResponse(result)

@app.post("/api/lot")
async def lot_scan(
    top: UploadFile = File(...),
    middle: UploadFile = File(...),
    bottom: UploadFile = File(...),
    grain: str = Form("Unknown"),
    temperature: Optional[float] = Form(None),
    humidity: Optional[float] = Form(None)
):
    paths = [await store_upload(top), await store_upload(middle), await store_upload(bottom)]
    result = analyze_lot(paths, grain)
    result["environment"] = climate_assessment(temperature, humidity, grain)
    result["storage"] = storage_advice(grain, result["overall_visual_quality"], result["environment"])
    record_id = save_analysis(grain, "three-point", result)
    result["id"] = record_id
    return JSONResponse(result)

@app.get("/api/history")
async def history():
    return {"items": list_history()}

@app.get("/api/history/{record_id}")
async def history_item(record_id: int):
    item = get_analysis(record_id)
    if not item:
        raise HTTPException(404, "Analysis not found")
    return item

@app.get("/api/knowledge/{grain}")
async def knowledge(grain: str):
    return get_knowledge(grain)

@app.post("/api/investigate")
async def deterioration(payload: dict):
    return investigate(payload)

@app.post("/api/storage")
async def storage(payload: dict):
    return storage_advice(
        payload.get("grain", "Unknown"),
        float(payload.get("quality", 80)),
        payload.get("environment", {})
    )

@app.post("/api/climate")
async def climate(payload: dict):
    return climate_assessment(
        payload.get("temperature"),
        payload.get("humidity"),
        payload.get("grain", "Unknown")
    )

@app.get("/api/report/{record_id}")
async def report(record_id: int):
    item = get_analysis(record_id)
    if not item:
        raise HTTPException(404, "Analysis not found")
    output = REPORTS / f"GrainScanAI_Report_{record_id}.pdf"
    create_pdf(item, output)
    return FileResponse(output, media_type="application/pdf", filename=output.name)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "GrainScan AI"}
