import cv2
import pytesseract
import imutils
import numpy as np

# Tesseract path (Windows users)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# 1. Read image
image = cv2.imread("input.jpg")
image = imutils.resize(image, width=500)
cv2.imshow("Original Image", image)

# 2. Convert to Gray
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray Image", gray)

# 3. Noise removal
gray = cv2.bilateralFilter(gray, 11, 17, 17)

# 4. Edge detection
edged = cv2.Canny(gray, 170, 200)
cv2.imshow("Edges", edged)

# 5. Find contours
cnts, _ = cv2.findContours(
    edged.copy(),
    cv2.RETR_LIST,
    cv2.CHAIN_APPROX_SIMPLE
)
cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:30]

plate = None

# 6. Loop through contours
for c in cnts:
    peri = cv2.arcLength(c, True)
    approx = cv2.approxPolyDP(c, 0.02 * peri, True)

    # License plate rectangle has 4 corners
    if len(approx) == 4:
        plate = approx
        break

# 7. Mask & extract plate
mask = np.zeros(gray.shape, np.uint8)
cv2.drawContours(mask, [plate], 0, 255, -1)

(x, y, w, h) = cv2.boundingRect(plate)
plate_img = gray[y:y+h, x:x+w]
cv2.imshow("License Plate", plate_img)

# 8. OCR to read text
# text = pytesseract.image_to_string(plate_img, config='--psm 8')
raw_text = pytesseract.image_to_string(
    plate_img,
    config='--psm 8 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
)

# CLEAN TEXT
text = "".join(c for c in raw_text if c.isalnum() or c == " ")
text = text.strip()

print("Detected License Plate Number:", text)

# 9. Draw rectangle and text
cv2.drawContours(image, [plate], -1, (0, 255, 0), 3)
cv2.putText(
    image,
    text.strip(),
    (x, y - 10),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.9,
    (0, 255, 0),
    2
)

cv2.imshow("Final Output", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
