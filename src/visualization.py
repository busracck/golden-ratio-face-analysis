import cv2


class FaceVisualizer:
    """
    Skor sonuçlarını frame üzerine yazdıran sınıf.
    """

    def __init__(self):
        # Yazı ayarları
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.font_scale = 0.6
        self.thickness = 2
        self.color = (0, 255, 0)  # Yeşil

        # Başlangıç konumu
        self.start_x = 20
        self.start_y = 40
        self.line_height = 30

    def draw_results(self, frame, result: dict):
        cv2.putText(frame, f"Rule Score : {result['rule_score']}",
                    (20, 40), self.font, 0.8, (0,255,0), 2)

        cv2.putText(frame, f"ML Score   : {round(result['ml_score'],1)}",
                    (20, 75), self.font, 0.8, (255,200,0), 2)

        cv2.putText(frame, f"Final      : {result['final_score']}",
                    (20, 110), self.font, 0.9, (0,200,255), 2)

        cv2.putText(frame, result["comment"],
                    (20, 150), self.font, 0.8, (200,255,200), 2)

