import os
import shutil

# Folder to organize
source_folder = "test_files"

# Track whether files were found
files_found = False

# File categories
file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"],
    "Documents": [".docx", ".txt"]
}

# Read all files in source folder
for file in os.listdir(source_folder):

    file_path = os.path.join(source_folder, file)

    # Check if it is a file
    if os.path.isfile(file_path):

        files_found = True

        # Get file extension
        extension = os.path.splitext(file)[1].lower()

        moved = False

        # Match extension with categories
        for folder_name, extensions in file_types.items():

            if extension in extensions:

                # Create category folder
                folder_path = os.path.join(source_folder, folder_name)

                os.makedirs(folder_path, exist_ok=True)

                # Move file
                shutil.move(
                    file_path,
                    os.path.join(folder_path, file)
                )

                print(f"{file} moved to {folder_name}")

                moved = True
                break

        # Move unsupported files to Others
        if not moved:

            other_folder = os.path.join(source_folder, "Others")

            os.makedirs(other_folder, exist_ok=True)

            shutil.move(
                file_path,
                os.path.join(other_folder, file)
            )

            print(f"{file} moved to Others")
            
if not files_found:
    print("No new files to organize")