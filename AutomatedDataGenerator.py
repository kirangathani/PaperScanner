# This is a harness for the Run.py script. Allows multiple runs of the Run.py
# for the different PDFs in the folder...

import Run
import os
import json
from SystemTools import SystemTools

def get_pdf_list_for_iterations() -> list:
    """Performs the required checks to ensure that (1) the PDF names we are trying to access are present in the 
    PDF folder, and (2) ensures that we are not repeating a run for a PDF which we have already analysed...
    
    The function goes into the folder, takes all the pdfs and then knocks out the pdfs which we have already processed.
    The remainder is the list of PDFs to process.
    
    NOTE - Should make function also tag the PDF responses with a notation saying the date on which they were analysed,
    as well as the prompt used for the analysis to track/enforce parity in analyses..."""

    # Get the path that joins the cwd to the PDFs folder path...
    cwd = os.getcwd()
    pdf_folder_path = os.path.join(cwd, "PDFs")
    pdf_file_organiser_path = os.path.join(cwd, "PDFFileOrganiser.json") # This is a .json for the PDFs which have already been analysed...

    # Create a list of the pdf files...
    pdf_files_list = [file for file in os.listdir(pdf_folder_path) if file.lower().endswith(".pdf")]

    # Remove PDFs from the list which have already been analysed...
    if os.path.exists(pdf_file_organiser_path):
        try:
            with open(pdf_file_organiser_path, "r") as file:
                pdf_file_organiser_data = json.load(file)
                list_of_analysed_pdfs = pdf_file_organiser_data.get("CompletedAnalyses", [])
        except json.JSONDecodeError:
            print(f"Error: the pdf_organiser json file failed to be decoded!")
    else:
        raise FileNotFoundError(f"Error! The filepath for the pdf_file_organiser does not lead to anything...")

    # Filtering out the already-analysed PDFs through a list comprehension...
    remaining_pdfs = [pdf for pdf in pdf_files_list if pdf not in list_of_analysed_pdfs]

    return remaining_pdfs
        
pdfs_to_analyse = get_pdf_list_for_iterations()

for pdf in pdfs_to_analyse:    
    
    # TODO - Are we missing code to generate the .txt file for the PDF here? I had a comment here suggesting that.
    
    # Change the config file input and output filenames...
    updated_config_dict = SystemTools.write_config("text_file", pdf)
    updated_config_dict = SystemTools.write_config("output_filename", pdf)
    
    # Run the main script with this version of the config file...
    Run.main()
    


