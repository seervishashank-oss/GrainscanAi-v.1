# GrainScan AI

A Python + FastAPI web application prototype for grain visual screening and storage decision support.

## Features
- Standard image upload / mobile camera capture through browser file input
- OpenCV image-level screening indicators
- Three-point Top / Middle / Bottom lot comparison
- Grain knowledge library
- Deterioration investigation checklist
- Moisture-meter reading interpretation
- Storage recommendations
- Ambient temperature / relative humidity assessment
- SQLite analysis history
- PDF report generation
- Browser text-to-speech helper (Jenny starter)

## Run locally
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000

## GitHub
Create a repository named `GrainScanAI`, then upload all project files. Do not upload `.venv`, `uploads`, generated reports, or database files.

## Deploy
A simple Render deployment can use:
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

For persistent history and uploads on a hosted service, configure a persistent disk or external database/object storage. Ephemeral free hosting may erase local SQLite data and uploaded files on restart/redeploy.

## Scientific limitations
The included OpenCV analyzer is a baseline heuristic, not a trained grain AI model. It calculates image-level pixel indicators and does not reliably identify individual grains, broken kernels, fungal/bacterial infection, mycotoxins, or actual moisture content. Ordinary RGB images cannot provide a dependable moisture percentage. Moisture must be measured with a calibrated grain moisture meter or a separately validated sensor/model.

Shelf life is intentionally not fabricated. A valid prediction needs grain species/variety, measured moisture, storage temperature and relative humidity history, packaging, pest/microbial status, and validation against real storage trials.

Before real deployment, add a trained and validated model, authentication, rate limiting, secure file handling, tests, and a persistent production database.
