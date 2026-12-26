import os
import shutil #helps perform file operations such as moving and copying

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
        # create the folder if it doesn't exist
        if not os.path.exists(os.path.join(directory, folder_name)):
            os.makedirs(os.path.join(directory, folder_name))
        # move the file to the appropriate folder
        shutil.move(
            os.path.join(directory, file),
            os.path.join(directory, folder_name, file)
        )
while True:
    print("\n===== FILE ORGANIZER =====")
    print("1. Organize Files")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        directory = input("Enter folder path: ")
        organize_files(directory)

    elif choice == "2":
        print("Exiting File Organizer...")
        break

    else:
        print("Invalid choice! Try again.")
print("File organization complete!")

directory = r"C:\Users\TANISHA\OneDrive\Desktop\test"
organize_files(directory)
