import easyocr
import cv2
import av
import threading
import numpy as np

from streamlit_webrtc import VideoProcessorBase


class LiveScanner(VideoProcessorBase):

    def __init__(self):
        self.reader = easyocr.Reader(
            ['en'],
            gpu=False
        )

        self.lock = threading.Lock()
        self.detected_text = []

        self.frame_count = 0

    def get_text(self):

        with self.lock:
            return list(self.detected_text)

    def recv(self, frame):

        image = frame.to_ndarray(
            format="bgr24"
        )

        self.frame_count += 1

        # Process every 8th frame
        if self.frame_count % 8 == 0:

            results = self.reader.readtext(
                image,
                detail=1
            )

            text_list = []

            for box, text, confidence in results:

                if confidence > 0.30:

                    text_list.append(text)

                    points = np.array(
                        box,
                        dtype=np.int32
                    )

                    cv2.polylines(
                        image,
                        [points],
                        True,
                        (0, 255, 0),
                        2
                    )

            with self.lock:
                self.detected_text = text_list

        return av.VideoFrame.from_ndarray(
            image,
            format="bgr24"
        )