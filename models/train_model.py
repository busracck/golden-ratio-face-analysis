import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

DATASET_PATH = "data/dataset.csv"
MODEL_PATH = "models/face_score_model.pkl"


def train():
    df = pd.read_csv(DATASET_PATH)

    X = df[
            [
                "face_ratio",
                "upper_lower_balance",
                "eye_face_ratio",
                "mid_face_ratio"
            ]
        ]
    
    y = df["rule_score"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(X_train, y_train)
    
    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)

    print(f" Ortalama mutlak hata (MAE): {mae:.2f}")

    
    joblib.dump(model, MODEL_PATH)
    print(f" Model kaydedildi: {MODEL_PATH}")


if __name__ == "__main__":
    train()
