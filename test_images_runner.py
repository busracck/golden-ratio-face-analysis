import cv2
import os

from src.face_landmarks import FaceLandmarks
from src.ratios import FaceRatios
from src.scoring import FaceScoring
from src.dataset_logger import log_to_dataset
from models.predict import FaceScorePredictor   


def run_test_images():

    IMAGE_DIR = "data/test_images"

    face=FaceLandmarks()
    ratios_calc = FaceRatios()
    scorer = FaceScoring()
    predictor=FaceScorePredictor()


    for file in os.listdir(IMAGE_DIR):
        if not file.lower().endswith((".jpg", ".png")):
            continue

        path = os.path.join(IMAGE_DIR, file)
        img = cv2.imread(path)

        if img is None:
            print(f"{file} okunamadı")
            continue

        landmarks = face.process(img)
        if not landmarks:
            print(f"{file} → yüz bulunamadı")
            continue

        ratios = ratios_calc.calculate(landmarks)
        if not ratios:
            print(f"{file} → oran hesaplanamadı")
            continue


        # 🔹 Rule score
        rule_result = scorer.score(ratios)
        rule_score = rule_result["score"]

        # 🔹 ML score
        ml_score = predictor.predict(ratios)

        # 🔹 Final score
        final_score = round(0.7 * rule_score + 0.3 * ml_score, 1)

        # Dataset'e SADECE rule score yazıyoruz (doğru olan bu)
        log_to_dataset(ratios, rule_score)

        # 🔹 Karşılaştırmalı çıktı
        print(f"\n{file}")
        print(f"  Rule  : {rule_score}")
        print(f"  ML    : {ml_score}")
        print(f"  Final : {final_score}")
        print(f"  Yorum : {rule_result['comment']}")


if __name__ == "__main__":
    run_test_images()
