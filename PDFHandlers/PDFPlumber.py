import pdfplumber

with pdfplumber.open("Panis and Carreon, 2016 - TEA - Astaxanthin production from H. pluvialis.pdf") as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text() + "\n"

print(text)

