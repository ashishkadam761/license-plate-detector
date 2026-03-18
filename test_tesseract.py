import cv2
import pytesseract
import re

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\kadam\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

# Load image
img = cv2.imread(r"D:\Coding\PlateDetect-\car.webp")

if img is None:
    print("Image not found!")
    exit()

# Resize
img = cv2.resize(img, None, fx=2, fy=2)

# Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Threshold
_, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

# OCR
text = pytesseract.image_to_string(
    thresh,
    config='--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
)

# Extract valid plate
plate = re.findall(r'[A-Z]{2}\d{1,2}[A-Z]{1,2}\d{4}', text)

if plate:
    plate_number = plate[0]
    print("Detected Plate:", plate_number)

    # Show result on image
    cv2.putText(img, plate_number, (50,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,255,0), 2)

    cv2.imshow("License Plate Detection", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print("No plate detected")