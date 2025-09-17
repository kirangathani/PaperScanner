# PaperScanner

## Usage...

1. Select an LLM to use.
2. If you would like to scan a PDF of a paper, then ensure you have placed your PDF file in the PDFs directory, select a PDF scanner .py script, and run the scanner. The output will be in the form of a .txt file withing the OutputTextFiles directory. When you run the LLM, just make sure that you include adjust the script so that it corresponds to the name and location of your file...
3. Look into the LLM's API Requests folder. Find a suitable request or make your own. These requests are .py files containing one function each with the same name as the .py filename in PascalCase. They all simply return a hardcoded dict/json request. Modify as you wish.
4. Run the LLM in the Main[__].py file.

