import joblib
import pandas as pd

MODEL_PATH = "models/face_score_model.pkl"

class FaceScorePredictor:
    def __init__(self):
        self.model = joblib.load(MODEL_PATH)

        self.features = [
            "face_ratio", 
            "upper_lower_balance", 
            "eye_face_ratio", 
            "mid_face_ratio"
            ]
        
    def predict(self,ratios:dict)->float:

        # Dict → DataFrame (tek satır)
        X = pd.DataFrame([[ratios[f] for f in self.features]],
                         columns=self.features)

        # Tahmin
        prediction = self.model.predict(X)[0]

        return round(float(prediction), 2)