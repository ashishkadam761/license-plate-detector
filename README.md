# 🚗 AI License Plate Detection System

A simple **AI-powered License Plate Detection Web Application** built using **Python, OpenCV, Tesseract OCR, and Flask**.
The system allows users to upload a vehicle image and automatically extracts the **license plate number** from the image.

This project demonstrates the use of **Computer Vision and Optical Character Recognition (OCR)** for solving a real-world problem such as vehicle identification.

---
## 📸 Screenshots

### 🖥️ Application Interface

![Screenshot1](screenshots/platedetect1.png)

### 🚘 Upload Vehicle Image

![Screenshot2](screenshots/platedetect2.png)

### 🔍 Detected Plate Result

![Screenshot3](screenshots/platedetect3.png)

## 📌 Features

* Upload a vehicle image through a web interface
* Automatic license plate detection
* Optical Character Recognition (OCR) using Tesseract
* Image preprocessing using OpenCV
* Modern and responsive web UI
* Displays uploaded image along with detected plate number

---

## 🛠️ Technologies Used

### 🛠 Technologies Used

- **Python** – Core programming language used to build the backend logic and integrate all components.
- **Flask** – Lightweight web framework used to create the web application and handle image uploads.
- **OpenCV** – Used for image processing tasks like resizing, grayscale conversion, edge detection, and contour detection.
- **Tesseract OCR** – Extracts the license plate text from the processed vehicle image.
- **Pillow (PIL)** – Handles uploaded images and converts them into a format suitable for processing.
- **HTML** – Provides the structure of the web interface where users upload images.
- **CSS** – Styles the web interface to make it visually appealing and responsive.
- **JavaScript** – Adds client-side interactivity like file selection and UI behavior.

---

## ⚙️ How It Works

The system follows these steps:

1. User uploads a vehicle image.
2. Image is processed using **OpenCV**.
3. Edges and contours are detected to locate possible plate regions.
4. Candidate regions are processed using **adaptive thresholding**.
5. **Tesseract OCR** extracts characters from the image.
6. A regex pattern identifies valid license plate formats.
7. The detected plate number is displayed on the website.

---

## 📂 Project Structure

```
PlateDetect/
│
├── app.py
├── test_tesseract.py
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── uploads/
│
└── README.md
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/license-plate-detector.git
cd license-plate-detector
```

### 2️⃣ Install Dependencies

```
pip install flask opencv-python pytesseract pillow
```

### 3️⃣ Install Tesseract OCR

Download and install Tesseract from:
https://github.com/tesseract-ocr/tesseract

Then update the path in `app.py` if required:

```
pytesseract.pytesseract.tesseract_cmd = "path_to_tesseract.exe"
```

### 4️⃣ Run the Application

```
python app.py
```

### 5️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---



---

## 🚧 Limitations

* Detection accuracy depends on **image clarity**
* Works best with **front-facing license plates**
* May struggle with **very small or blurred plates**

---

## 🔮 Future Improvements

* AI-based license plate detection using **YOLO**
* Bounding box around detected plates
* Real-time detection using **camera feed**
* Database logging for detected vehicles
* Integration with **traffic monitoring systems**

---

## 👨‍💻 Author

**Ashish Kadam**
Final Year B.Tech – Information Technology

---

⭐ If you found this project helpful, feel free to **star the repository**!

