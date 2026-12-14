
import streamlit as st
import pytesseract
import cv2
import numpy as np
import pandas as pd
from pytesseract import Output
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


st.title("OCR Text Extractor")
st.write("Upload an image and extract text using OCR.")


uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    
    image = Image.open(uploaded_file).convert("RGB")

    st.subheader("Original Image")
    st.image(image, caption="Original Image")

   
    image_array = np.array(image)

    gray_image = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )

    st.subheader("Grayscale Image")
    st.image(gray_image, caption="Grayscale Image")

 
    _, bw_image = cv2.threshold(
        gray_image,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    st.subheader("Binary Image")
    st.image(bw_image, caption="Binary Image")

    if st.button("Extract Text"):

        # OCR from original image
        original_text = pytesseract.image_to_string(image)

        # OCR from binary image
        binary_text = pytesseract.image_to_string(bw_image)

        # Display extracted text
        st.subheader("Original Image OCR")
        st.text_area(
            "Extracted Text",
            original_text,
            height=200
        )

        st.subheader("Binary Image OCR")
        st.text_area(
            "Extracted Text",
            binary_text,
            height=200
        )

        # Extract word positions and confidence
        data = pytesseract.image_to_data(
            bw_image,
            output_type=Output.DICT
        )

        # Create confidence-score data
        confidence_data = []

        for i in range(len(data["text"])):

            word = data["text"][i].strip()
            confidence = float(data["conf"][i])

            if word and confidence > 0:
                confidence_data.append({
                    "Word": word,
                    "Confidence Score": round(confidence, 2)
                })

        # Convert into DataFrame
        df = pd.DataFrame(confidence_data)

        # Display confidence table
        st.subheader("OCR Confidence Scores")
        st.dataframe(df, use_container_width=True)

        # Copy original image for bounding boxes
        detected_image = image_array.copy()

        # Number of detected entries
        n_boxes = len(data["text"])

        # Draw bounding boxes
        for i in range(n_boxes):

            x = data["left"][i]
            y = data["top"][i]
            w = data["width"][i]
            h = data["height"][i]

            word = data["text"][i].strip()
            confidence = float(data["conf"][i])

            if word and confidence > 0:

                cv2.rectangle(
                    detected_image,
                    (x, y),
                    (x + w, y + h),
                    (255, 0, 0),
                    2
                )

        # Display detected words
        st.subheader("Detected Words")
        st.image(
            detected_image,
            caption="Image with Bounding Boxes"
        )

        # Combine OCR results
        result = (
            "ORIGINAL IMAGE OCR\n"
            "------------------\n"
            + original_text
            + "\n\nBINARY IMAGE OCR\n"
            "----------------\n"
            + binary_text
        )

        # Download extracted text
        st.download_button(
            label="Download Extracted Text",
            data=result,
            file_name="ocr_results.txt",
            mime="text/plain"
        )
