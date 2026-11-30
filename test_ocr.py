import cv2
from ocr_engine import TextScanner

scanner = TextScanner()

image = cv2.imread("Screenshot 2025-09-20 140745.png")

results = scanner.scan_image(image)

for result in results:
    print(result["text"])