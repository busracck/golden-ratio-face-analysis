import math
class FaceRatios:
    def _distance(self,p1, p2):
        dx=p1.x-p2.x
        dy=p1.y-p2.y
        return math.sqrt(dx*dx+dy*dy)

    def calculate(self,landmarks):
        forehead=landmarks.landmark[10]
        chin=landmarks.landmark[152]

        left_face = landmarks.landmark[234]
        right_face = landmarks.landmark[454]

        left_eye = landmarks.landmark[33]
        right_eye = landmarks.landmark[263]

        nose = landmarks.landmark[1]
        
        face_height=self._distance(forehead,chin)
        face_width=self._distance(left_face,right_face)
        eye_distance=self._distance(left_eye,right_eye)
        lower_face = self._distance(nose, chin)
        upper_face = self._distance(forehead, nose)

    
        if face_width == 0 or face_height == 0 or lower_face == 0:
            return None

        return {
            "face_ratio": face_height / face_width,
            "upper_lower_balance": upper_face / lower_face,
            "eye_face_ratio": eye_distance / face_width,
            "mid_face_ratio": lower_face / face_height
        }


