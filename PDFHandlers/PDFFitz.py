import fitz  # PyMuPDF

ligature_replacements = {
    "ﬁ": "fi",
    "ﬂ": "fl",
    "ﬀ": "ff",
    "ﬃ": "ffi",
    "ﬄ": "ffl",
    "ﬅ": "ft",
    "ﬆ": "st"
}

doc = fitz.open("Panis and Carreon, 2016 - TEA - Astaxanthin production from H. pluvialis.pdf")
number_of_pages = doc.page_count
print(f"Number of Pages: {number_of_pages}")

text = ""
for page_num in range(number_of_pages):
    print(f"GETTING PAGE {page_num}")
    page = doc[page_num]
    text_for_this_page = page.get_text().encode("utf-8")
    text += page.get_text() + "\n"

for ligature, replacement in ligature_replacements.items():
    text = text.replace(ligature, replacement)

print(len(text))

with open("output.txt", "w", encoding="utf-8") as file:
    file.write(text)
