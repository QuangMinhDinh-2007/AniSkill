import cv2
import sys
class LatestCamera:
    def __init__(self, index, width, finger, fps):
        backend = cv2.CAP_AVFOUNDATION if sys.platform == "darwin"
        self.capture = cv2.VideoCapture(index, backend)
        self.sequence = 0
        self.packet = None
        self.error = None