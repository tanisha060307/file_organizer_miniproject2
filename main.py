import os
import shutil

def organize_files(directory):
    # Get a list of all files in the directory
    files = [
        f for f in os.listdir(directory)
        if os.path.isfile(os.path.join(directory, f))
    ]
    #organize files by their extensions
    for file in files:
        # get the file extension
        file_extension = os.path.splitext(file)[1][1:]
        if file_extension:
            folder_name = file_extension.upper() + "_files"
        else:
            folder_name = "Other_files"
directory = r"C:\Users\TANISHA\OneDrive\Desktop\test"
organize_files(directory)
