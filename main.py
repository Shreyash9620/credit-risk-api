import joblib
import pandas as pd 
from fastapi import FastAPI
from pydantic import BaseModel, Field 
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")

bundle = joblib.load('model.joblib')
model = bundle["model"]
FEATURES = bundle['features']
THRESHOLD = bundle['threshold']

app = FastAPI(title = "Credit Default API")

class Applicant(BaseModel):
    LIMIT_BAL:float = Field(gt=0)
    AGE: int = Field(ge=18, le=100)
    PAY_0: int = Field(ge=-2, le=8)
    PAY_2: int = Field(ge=-2, le=8)
    BILL_AMT1: float
    PAY_AMT1: float = Field(ge=0)

@app.get("/")
def home():
    return {"message": "Credit Default API", "docs": "/docs"}

@app.get('/health')
def health():
    return {"status":"ok"}

@app.post('/predict')
def predict(a:Applicant):
    X = pd.DataFrame([a.model_dump()])[FEATURES]
    p = float(model.predict_proba(X)[0,1])
    decision = "refer" if p >= THRESHOLD else "approve"
    logging.info(f"prediction pd={p:.4f} decision={decision}")
    return {
        "probability_of_default": round(p, 4),
        "decision": decision,
        "threshold": THRESHOLD,
    }

