# OCR Text Extractor using Python and Streamlit

## Project Overview

This project is an Optical Character Recognition (OCR) application that extracts text from uploaded images using Python, OpenCV, and Tesseract OCR.

The application provides a simple web interface built with Streamlit. It performs image preprocessing, extracts text, displays word-level confidence scores, and identifies text locations using bounding boxes.

## Features

- Upload images in JPG, JPEG, and PNG formats.
- Display the original image.
- Convert images into grayscale.
- Apply Otsu's thresholding for image preprocessing.
- Extract text from original and binary images.
- Display OCR confidence scores for recognized words.
- Detect word locations using bounding boxes.
- Download extracted text as a TXT file.

## Technologies Used

- Python
- OpenCV
- Pytesseract
- Tesseract OCR
- Streamlit
- NumPy
- Pandas
- Pillow

## Project Structure

```text
OCR/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
└── screenshot/
    ├── Original_image_ss.png
    ├── GrayScale_image_ss.png
    ├── Binary_image_ss.png
    ├── text_extracted_ss.png
    ├── Confidence_score_ss.png
    └── Detected_words_ss.png
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/biyajomon11/text--extractor--OCR.git
```

### 2. Navigate to the project folder

```bash
cd text--extractor--OCR
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Tesseract OCR

Install Tesseract OCR separately and update its executable path in `app.py` if necessary.

### 7. Run the application

```bash
streamlit run app.py
```

## How It Works

1. The user uploads an image.
2. The application converts the image into grayscale.
3. Otsu's thresholding converts it into a binary image.
4. Tesseract OCR extracts text from the original and processed images.
5. Word-level confidence scores and bounding boxes are generated.
6. The user can download the extracted text.

## Learning Outcomes

- Practical experience with image processing using OpenCV.
- Understanding OCR and Tesseract.
- Image preprocessing techniques.
- Extracting text and word-level confidence scores.
- Building an interactive application using Streamlit.

## Application Screenshots

### Original Image

![Original Image](screenshot/Original_image_ss.png)

### Image Preprocessing

**Grayscale Image**

![Grayscale Image](screenshot/GrayScale_image_ss.png)

**Binary Image**

![Binary Image](screenshot/Binary_image_ss.png)

### Extracted Text

![Extracted Text](screenshot/text_extracted_ss.png)

### Confidence Scores

![Confidence Scores](screenshot/Confidence_score_ss.png)

### Bounding Box Detection

![Detected Words](screenshot/Detected_words_ss.png)

## Future Improvements

- Support for PDF document processing.
- Download confidence-score reports.
- Improve OCR accuracy through additional preprocessing techniques.
- Deploy the application online.

## Author

**Biya Jomon**

GitHub: https://github.com/biyajomon11