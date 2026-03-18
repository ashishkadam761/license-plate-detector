import cv2
import pytesseract
import re
import os
from flask import Flask, render_template, request
from PIL import Image

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\kadam\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"


def detect_plate(image_path):

    print("Reading image from:", image_path)

    img = cv2.imread(image_path)

    if img is None:
        return "Image could not be read"

    # Resize image
    img = cv2.resize(img, None, fx=2, fy=2)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Reduce noise
    gray = cv2.bilateralFilter(gray, 11, 17, 17)

    # Edge detection
    edged = cv2.Canny(gray, 30, 200)

    # Find contours
    contours, _ = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:30]

    # Try OCR on each contour
    for contour in contours:

        x, y, w, h = cv2.boundingRect(contour)

        plate_img = gray[y:y+h, x:x+w]
        plate_img = cv2.resize(plate_img, None, fx=2, fy=2)

        blur = cv2.GaussianBlur(plate_img, (5,5), 0)

        thresh = cv2.adaptiveThreshold(
            blur,
            255,
            cv2.ADAPTIVE_THRESH_MEAN_C,
            cv2.THRESH_BINARY_INV,
            15,
            3
)
        

        text = pytesseract.image_to_string(
            thresh,
            config='--oem 3 --psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
        )

        text = text.replace(" ", "").replace("\n", "")

        print("OCR RAW OUTPUT:", text)

        plate = re.findall(r'[A-Z]{2}\d{1,2}[A-Z]{1,2}\d{4}', text)

        if plate:
            return plate[0]

    return "No Plate Detected"


@app.route("/", methods=["GET", "POST"])
def index():

    plate_number = None
    image_file = None

    if request.method == "POST":

        file = request.files.get("image")

        if file and file.filename != "":

            filename = "upload.jpg"
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

            # Convert uploaded image to JPG
            image = Image.open(file)
            image = image.convert("RGB")
            image.save(filepath)

            print("Saved converted image to:", filepath)

            plate_number = detect_plate(filepath)

            image_file = filename

    return render_template("index.html", plate=plate_number, image=image_file)


if __name__ == "__main__":
    app.run(debug=True)