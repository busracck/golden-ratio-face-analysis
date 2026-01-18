
from src.dataset_logger import log_to_dataset

def run_camera():
    import cv2
    from src.camera import Camera
    from src.face_landmarks import FaceLandmarks
    from src.ratios import FaceRatios
    from src.scoring import FaceScoring
    from src.visualization import FaceVisualizer

    camera = Camera()
    face = FaceLandmarks()
    ratios_calc = FaceRatios()
    scorer = FaceScoring()
    visualizer = FaceVisualizer()
    from models.predict import FaceScorePredictor

    predictor = FaceScorePredictor()


    camera.open()

    scores_buffer = []
    BUFFER_SIZE = 10

    locked = False
    current_result = None

    try:
        while True:
            frame = camera.get_frame()
            landmarks = face.process(frame)

            if landmarks and not locked:
                ratios = ratios_calc.calculate(landmarks)
                if ratios:
                    result = scorer.score(ratios)
                    scores_buffer.append(result["score"])

                    # ML skoru
                    ml_score = predictor.predict(ratios)

                    if len(scores_buffer) > BUFFER_SIZE:
                        scores_buffer.pop(0)

                    avg_score = int(sum(scores_buffer) / len(scores_buffer))
                    final_score = round(0.7 * avg_score + 0.3 * ml_score, 1)

                    if avg_score >= 90:
                        comment = "Altın Orana Çok Yakın"
                    elif avg_score >= 75:
                        comment = "Uyumlu"
                    elif avg_score >= 60:
                        comment = "Orta"
                    else:
                        comment = "Altın Orandan Uzak"

                    current_result = {
                        "rule_score": avg_score,
                        "ml_score": ml_score,
                        "final_score": final_score,
                        "comment": comment
                    }

                    log_to_dataset(ratios, avg_score)


            if landmarks:
                face.draw(frame, landmarks)  # debug, istersen kapat

            if current_result:
                visualizer.draw_results(frame, current_result)

            cv2.putText(
                frame,
                "L: Kilitle | R: Sifirla | Q: Cikis",
                (20, frame.shape[0] - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (200, 200, 200),
                2
            )

            cv2.imshow("Golden Ratio Face", frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            elif key == ord("l"):
                locked = not locked
            elif key == ord("r"):
                scores_buffer.clear()
                current_result = None
                locked = False
    finally:
        camera.release()
