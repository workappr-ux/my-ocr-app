import streamlit as st
import pandas as pd
import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes
import io

st.title("📸 Photo & PDF to Excel")

uploaded_file = st.file_uploader("File upload karein...", type=['png', 'jpg', 'jpeg', 'pdf'])

if uploaded_file is not None:
    st.write("Processing...")
    text = ""
    if uploaded_file.type == "application/pdf":
        images = convert_from_bytes(uploaded_file.read())
        for img in images:
            text += pytesseract.image_to_string(img)
    else:
        image = Image.open(uploaded_file)
        text = pytesseract.image_to_string(image)
    
    data =[line.split() for line in text.split('\n') if line.strip()]
    df = pd.DataFrame(data)
    st.dataframe(df)
    
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df.to_excel(writer, index=False)
    
    st.download_button("Download Excel", buffer.getvalue(), "data.xlsx", "application/vnd.ms-excel")
