from fastapi import FastAPI
from App.schema.input import ModelInput
from App.services.model_services import ModelService

App = FastAPI(title="Credit Scoring API")

model_service = ModelService()

@App.get("/")
def home():
    return {"message": "API de scoring"}

@App.post("/predict")
def predict(data: ModelInput):
    result = model_service.predict(data)
    return result