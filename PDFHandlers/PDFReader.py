from PyPDF2 import PdfReader

reader = PdfReader("Panis and Carreon, 2016 - TEA - Astaxanthin production from H. pluvialis.pdf")

text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"
    
print(text)

