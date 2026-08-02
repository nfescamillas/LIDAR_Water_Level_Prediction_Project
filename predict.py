import pickle
import pandas as pd
from pycaret.classification import load_model, predict_model
from fastapi import FastAPI
import uvicorn
from typing import Dict, Any


model = load_model('model')


app = FastAPI(title="Water Level Prediction API", description="API for predicting water level based on sensor data", version="1.0.0")

@app.post("/predict")
def predict(data: Dict[str, Any]):
    df = pd.DataFrame([data])
    predictions = predict_model(model, data=df)
    final_label =predictions['prediction_label'].values
    return {"Water Level %": final_label[0]}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9696)