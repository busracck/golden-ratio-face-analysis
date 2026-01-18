from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import cv2
import numpy as np

from src.face_landmarks import FaceLandmarks
from src.ratios import FaceRatios
from src.scoring import FaceScoring
from models.predict import FaceScorePredictor

"""

python -m uvicorn api.main:app --reload


"""
app = FastAPI(title="Golden Ratio Face")

# HTML & static
templates = Jinja2Templates(directory="api/templates")
app.mount("/static", StaticFiles(directory="api/static"), name="static")

# Core objects
face = FaceLandmarks()
ratios_calc = FaceRatios()
scorer = FaceScoring()
predictor = FaceScorePredictor()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/analyze")
async def analyze_face(file: UploadFile = File(...)):
    contents = await file.read()
    np_img = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    if img is None:
        return {"error": "Görüntü okunamadı"}

    landmarks = face.process(img)
    if not landmarks:
        return {"error": "Yüz bulunamadı"}

    ratios = ratios_calc.calculate(landmarks)
    if not ratios:
        return {"error": "Oranlar hesaplanamadı"}

    rule_result = scorer.score(ratios)
    rule_score = rule_result["score"]

    ml_score = predictor.predict(ratios)
    final_score = round(0.7 * rule_score + 0.3 * ml_score, 1)

    return {
        "rule_score": rule_score,
        "ml_score": ml_score,
        "final_score": final_score,
        "comment": rule_result["comment"]
    }
