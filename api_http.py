from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

import pipeline_class_churn
from constants import PIPELINE_PATH, API_HOST, API_PORT
from CustomerChurnModels import *

app = FastAPI(title="TeleConnect Churn API")

def load_pipeline():
    caminho = Path(PIPELINE_PATH)
    if caminho.exists():
        return joblib.load(caminho)
    else:
        return pipeline_class_churn.main()
        

pipeline = load_pipeline()

@app.get("/")
def ping():
    return "TeleConnect Churn API esta rodando"
    


@app.post("/predict")
def predict(cliente: CustomerChurn) -> dict:
    
    # Afe
    data = dict_to_PascalCase(cliente.model_dump())
    data["StreamingTV"] = data["StreamingTv"]
    data["tenure"] = data["Tenure"]
    data["gender"] = data["Gender"]

    df = pd.DataFrame([data])
    probabilidade = float(pipeline.predict_proba(df)[0, 1])
    classe = int(pipeline.predict(df)[0])

    return {
        "churn_probability": round(probabilidade, 4),
        "churn_prediction": classe,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api_http:app", host=API_HOST, port=API_PORT, reload=True)


def dict_to_PascalCase(data:dict) -> dict:
    return {
        ''.join(word.capitalize() for word in key.split('_')): value
        for key, value in data.items()
    }