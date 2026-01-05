import os
import subprocess
import zipfile

# Constants
DATASET_URL = "https://physionet.org/static/published-projects/ptb-xl/ptb-xl-a-large-publicly-available-electrocardiography-dataset-1.0.3.zip"
ZIP_NAME = "ptb-xl-1.0.3.zip"
EXTRACT_FOLDER = "./ptb-xl-data"

def download_and_extract():
    # 1. Download via wget (faster/more robust than requests for large files)
    if not os.path.exists(ZIP_NAME):
        print(f"Downloading PTB-XL from {DATASET_URL}...")
        # using subprocess to call wget ensures we get a progress bar in terminal
        subprocess.run(["wget", "-O", ZIP_NAME, DATASET_URL])
    else:
        print("Zip file already exists. Skipping download.")

    # 2. Extract
    if not os.path.exists(EXTRACT_FOLDER):
        print("Extracting data...")
        with zipfile.ZipFile(ZIP_NAME, 'r') as zip_ref:
            zip_ref.extractall(EXTRACT_FOLDER)
        
        # PhysioNet zips often have a nested folder structure, let's normalize it
        # The zip usually extracts to a folder named "ptb-xl-a-large...1.0.3"
        # For simplicity, we just leave it or rename it manually if needed.
        print(f"Extraction complete. Data is in {EXTRACT_FOLDER}")
    else:
        print("Data folder already exists. Ready to go.")

if __name__ == "__main__":
    download_and_extract()