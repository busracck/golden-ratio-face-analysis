import cv2


class Camera:
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.kamera = None

    def open(self):
        self.kamera = cv2.VideoCapture(self.camera_index)
        if not self.kamera.isOpened():
            raise RuntimeError("Kamera açılamadı")

    def get_frame(self):
        if self.kamera is None:
            raise RuntimeError("Kamera açık değil")

        ret, frame = self.kamera.read()
        if not ret:
            raise RuntimeError("Görüntü alınamadı")

        return frame

    def release(self):
        if self.kamera is not None:
            self.kamera.release()
            cv2.destroyAllWindows()
