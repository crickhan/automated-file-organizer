'''
This program automatically organises files in a specified directory based on their file extensions.
It creates separate folders for different file categories, such as Images, Videos, Documents,
Audio, Archives, and Data, and moves each file into its corresponding folder.
'''

import os
import shutil

File_Categories = {
    "Images" : [".jpeg", ".jpg", ".png", ".gif", ".bmp", ".tiff", ".webp"],
    "Videos" : [".mp4", ".mkv", ".flv", ".avi", ".mov"],
    "Documents" : [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".exe"],
    "Audio" : [".mp3", ".wav", ".aac", ".flac"],
    "Archives" : [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Data" : [".csv", ".json", ".xml"],
    "Others" : []
}

def organize_files(directory):
    '''Organizes files in the given directory based on their file type'''
    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a valid directory.")
        return
    for category in File_Categories:
        folder_path = os.path.join(directory, category)
        os.makedirs(folder_path, exist_ok=True)

    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        if os.path.isdir(file_path):
            continue

        file_moved = False
        for category, extensions in File_Categories.items():
            if any(filename.lower().endswith(ext) for ext in extensions):
                shutil.move(file_path, os.path.join(directory, category, filename))
                file_moved = True
                break
        if not file_moved:
                shutil.move(file_path, os.path.join(directory, "Others", filename))
    print("File organization completed successfully!")
directory_to_be_organized = input("Enter the directory path to oraganize: ")
organize_files(directory_to_be_organized)