# 🚗 License Plate Recognition (LPR) using AI

This project implements an **AI-based License Plate Recognition (LPR)** system using **OpenCV** and **Tesseract OCR** to automatically detect and read vehicle number plates from images.

---

## 📌 Project Overview

License Plate Recognition is a computer vision application that:
- Detects the license plate from a vehicle image
- Extracts the number plate region
- Uses Optical Character Recognition (OCR) to read the text

This system can be used in:
- Toll gate automation
- Parking management systems
- Traffic monitoring
- Smart city applications

---

## 🧠 Technologies Used

- **Python**
- **OpenCV** – Image processing and contour detection
- **Tesseract OCR** – Text recognition
- **Pytesseract** – Python wrapper for Tesseract
- **Imutils**
- **NumPy**

---

## 🗂 Project Structure

License-Plate-Recognition-LPR/
│
├── lpr.py # Main Python script
├── input.jpg # Input vehicle image
├── README.md # Project documentation


---

## ⚙️ Installation & Setup

### 1️⃣ Install Required Libraries
```bash
pip install opencv-python pytesseract imutils numpy
2️⃣ Install Tesseract OCR
Download from:
https://github.com/tesseract-ocr/tesseract

Update path in code (Windows):

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
▶️ How to Run the Project
Place the vehicle image as input.jpg

Run the Python script:

python lpr.py
🔍 Working Methodology
Image Acquisition

Read and resize vehicle image

Preprocessing

Convert image to grayscale

Remove noise using bilateral filter

Edge Detection

Apply Canny edge detection

Contour Detection

Detect and sort contours by area

Select top 30 largest contours

Identify rectangular contour (license plate)

Plate Extraction

Extract Region of Interest (ROI)

OCR

Apply Tesseract OCR with character whitelist

Clean unwanted characters

Output Display

Draw bounding box

Display detected license plate number

📸 Sample Output
Detected License Plate Number: MH 20 EE 7602
The final output window shows:

License plate highlighted

Recognized plate number displayed on the image