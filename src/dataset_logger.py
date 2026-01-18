import csv
import os

DATASET_PATH = "data/dataset.csv"

HEADERS=[
            "face_ratio",
            "upper_lower_balance",
            "eye_face_ratio",
            "mid_face_ratio",
            "rule_score"

]

def log_to_dataset(ratios:dict, score:int):
    file_exists = os.path.exists(DATASET_PATH)

    with open(DATASET_PATH, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        if not file_exists:
            writer.writeheader()

        writer.writerow({
        "face_ratio": round(ratios["face_ratio"], 4),
        "upper_lower_balance": round(ratios["upper_lower_balance"], 4),
        "eye_face_ratio": round(ratios["eye_face_ratio"], 4),
        "mid_face_ratio": round(ratios["mid_face_ratio"], 4),
        "rule_score": score
        })

    