from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from main import run
import os
app = FastAPI()

class ReportsDates(BaseModel):
    MONDAY: str
    SUNDAY: str
    MONDAY_PREV: str
    SUNDAY_PREV: str

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post('/generate_reports')
def generate_reports(dates: ReportsDates):
    print(dates)
    paths = run(dates.MONDAY, dates.SUNDAY, dates.MONDAY_PREV, dates.SUNDAY_PREV)

    # Convertimos las rutas del PC a enlaces web del servidor de Python (puerto 8000)
    web_urls = [f"http://localhost:8000/static/{os.path.basename(p)}" for p in paths if p]
    return web_urls

# Servimos la carpeta output para que sea accesible desde el navegador
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = os.path.join(BASE_DIR, 'output')
app.mount("/static", StaticFiles(directory=OUTPUT_PATH), name="static")