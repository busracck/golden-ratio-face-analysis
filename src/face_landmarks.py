import cv2
import mediapipe as mp


class FaceLandmarks:
    def __init__(self):
        # MediaPipe face mesh modülü
        self.mp_face_mesh = mp.solutions.face_mesh

        # Yüz modeli (468 nokta)
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True
        )

        # Çizim araçları
        self.mp_draw = mp.solutions.drawing_utils

    def process(self, frame):
        """
        Frame içinden yüz landmark'larını çıkarır.
        Geriye landmark listesi döner, yüz yoksa None döner.
        """

        # OpenCV BGR, MediaPipe RGB ister
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = self.face_mesh.process(rgb_frame)

        if not results.multi_face_landmarks:
            return None

        # İlk yüzü alıyoruz
        return results.multi_face_landmarks[0]

    def draw(self, frame, landmarks):
        """
        Yüz landmark'larını frame üzerine çizer.
        """
        self.mp_draw.draw_landmarks(
            image=frame,
            landmark_list=landmarks,
            connections=self.mp_face_mesh.FACEMESH_TESSELATION
        )

        