
import os
import shutil

# Define folder paths
source_folder = "images"
destination_folder = "moved_images"

# Check whether source folder exists
if not os.path.exists(source_folder):
    print("Source folder not found!")
else:

    # Create destination folder if it does not exist
    os.makedirs(destination_folder, exist_ok=True)

    # Get all files from source folder
    files = os.listdir(source_folder)

    # Track moved files
    count = 0

    # Move JPG and JPEG files
    for file in files:

        if file.lower().endswith((".jpg", ".jpeg")):

            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)

            # Avoid overwriting files with the same name
            if os.path.exists(destination_path):
                print(f"Skipped: {file} (already exists)")
                continue

            shutil.move(source_path, destination_path)

            print(f"Successfully moved: {file}")
            count += 1

    print("\n--------------------------------")
    print("TASK 3 COMPLETED SUCCESSFULLY!")
    print("Total images moved:", count)
    print("--------------------------------")
