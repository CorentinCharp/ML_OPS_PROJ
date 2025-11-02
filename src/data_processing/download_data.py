import os
import zipfile
from kaggle.api.kaggle_api_extended import KaggleApi

# --- Configuration ---
# The unique identifier for the Kaggle dataset
KAGGLE_DATASET_ID = "ismailpromus/skin-diseases-image-dataset"

# The 6 classes your group chose to keep
# You can change these to any of the 10 available classes.
CLASSES_TO_KEEP = ['Melanoma', 'Seborrheic Keratosis', 'Benign Keratosis', 'Actinic Keratosis', 'Vascular Lesion', 'Dermatofibroma']

# Local directory to save the final processed data
SAVE_DIR = "data/raw"
# Temporary directory to download and unzip the file
DOWNLOAD_DIR = "data/temp_download"
ZIP_FILE_NAME = "skin-diseases-image-dataset.zip"

def download_and_prepare_dataset():
    """
    Downloads the dataset from Kaggle, unzips it, and filters for the desired classes.
    """
    # 1. Create necessary directories
    os.makedirs(SAVE_DIR, exist_ok=True)
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    print(f"Directories '{SAVE_DIR}' and '{DOWNLOAD_DIR}' are ready.")

    # 2. Download the dataset using the Kaggle API
    zip_file_path = os.path.join(DOWNLOAD_DIR, ZIP_FILE_NAME)
    if not os.path.exists(zip_file_path):
        print(f"Downloading dataset '{KAGGLE_DATASET_ID}' from Kaggle...")
        try:
            # Initialize the Kaggle API (automatically reads from ~/.kaggle/kaggle.json)
            api = KaggleApi()
            api.authenticate()
            
            # Download the dataset
            api.dataset_download_files(
                KAGGLE_DATASET_ID,
                path=DOWNLOAD_DIR,
                unzip=True
            )
            print("Dataset downloaded and unzipped successfully.")
        except Exception as e:
            print(f"Error downloading from Kaggle: {e}")
            print("Please ensure:")
            print("  1. The Kaggle API package is installed: pip install kaggle")
            print("  2. Your kaggle.json is in the correct location:")
            print("     - Windows: C:\\Users\\<username>\\.kaggle\\kaggle.json")
            print("     - Linux/Mac: ~/.kaggle/kaggle.json")
            print("  3. Your kaggle.json contains valid credentials (username and API key)")
            return
    else:
        print("Dataset already downloaded. Skipping download.")

    # 3. Identify the source directory of the images
    # The Kaggle dataset unzips into a folder named 'IMG_CLASSES'
    unzipped_source_dir = os.path.join(DOWNLOAD_DIR, "IMG_CLASSES")
    if not os.path.isdir(unzipped_source_dir):
        print(f"Error: Expected directory '{unzipped_source_dir}' not found after unzipping.")
        return

    # 4. Filter and move the selected class folders
    print(f"Filtering for the {len(CLASSES_TO_KEEP)} selected classes...")
    for class_name in os.listdir(unzipped_source_dir):
        source_class_path = os.path.join(unzipped_source_dir, class_name)
        
        if os.path.isdir(source_class_path) and class_name in CLASSES_TO_KEEP:
            # Sanitize the class name to create a clean folder name
            clean_name = class_name.split(' ')[1].replace('-', '_')
            destination_class_path = os.path.join(SAVE_DIR, clean_name)
            
            # Move the directory
            if not os.path.exists(destination_class_path):
                os.rename(source_class_path, destination_class_path)
                print(f"  - Moved '{class_name}' to '{destination_class_path}'")
            else:
                print(f"  - Directory '{destination_class_path}' already exists. Skipping.")

    print("\nData preparation complete.")
    print(f"The selected data is now available in the '{SAVE_DIR}' directory.")

if __name__ == "__main__":
    download_and_prepare_dataset()