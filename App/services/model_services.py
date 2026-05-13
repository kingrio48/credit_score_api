from App.utils.preprocessing import preprocess_input
from App.schema.input import ModelInput
import joblib
import numpy as np

class ModelService:
    def __init__(self):
        
        self.model = joblib.load("App/model/credit_score.pkl")
        self.scaler = joblib.load("App/model/scaler.pkl") 

    def predict(self, data: ModelInput):
        input_dict = data.dict()
        df_processed = preprocess_input(input_dict)

        features_scaled = self.scaler.transform(df_processed) 

        prediction = self.model.predict(features_scaled)
        
        prob_class_0 = None
        prob_class_1 = None
        
        if hasattr(self.model, "predict_proba"):
            raw_proba = self.model.predict_proba(features_scaled)
            prob_class_0 = round(float(raw_proba[0][0]), 4)
            prob_class_1 = round(float(raw_proba[0][1]), 4)

        return {
            "prediction": int(prediction[0]),
            "probability_class_0": prob_class_0,
            "probability_class_1": prob_class_1
        }
