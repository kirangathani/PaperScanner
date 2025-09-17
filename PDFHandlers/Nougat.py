import os

filepath = '"Panis and Carreon, 2016 - TEA - Astaxanthin production from H. pluvialis.pdf"'
output_dir = "C:/Users/kiran/OneDrive/Desktop/gits/PaperScanner" # Use "." for current directory.

print(f"Current working directory:", os.getcwd())

result = os.system(f"nougat {filepath} -o {output_dir} --pages 1-5")
print(f"Command Result: ", result)

