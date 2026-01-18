class FaceScoring:
    def __init__(self):
        # Evrensel olarak kabul edilen ideal oranlar
        self.ideals = {
            "face_ratio": 1.618,
            "upper_lower_balance": 1.0,
            "eye_face_ratio": 0.46,
            "mid_face_ratio": 0.55
        }

        # Ünlü analizlerinde kullanılan ağırlık mantığı
        self.weights = {
            "face_ratio": 0.35,
            "upper_lower_balance": 0.25,
            "eye_face_ratio": 0.20,
            "mid_face_ratio": 0.20
        }

    def _closeness(self, value: float, ideal: float) -> float:
        score = 1 - abs(value - ideal) / ideal
        return max(score, 0)

    def score(self, ratios: dict) -> dict:
        total = 0

        for name, value in ratios.items():
            if name not in self.ideals:
                continue

            closeness = self._closeness(value, self.ideals[name])
            total += closeness * self.weights[name]

        percentage = int(total * 100)

        if percentage >= 90:
            comment = "Altın Orana Çok Yakın"
        elif percentage >= 75:
            comment = "Uyumlu"
        elif percentage >= 60:
            comment = "Orta"
        else:
            comment = "Altın Orandan Uzak"

        return {
            "score": percentage,
            "comment": comment
        }
