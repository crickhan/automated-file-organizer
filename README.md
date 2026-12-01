# File Organizer

## Internship Details

**Intern ID:** CITS9940

## 1. Project Overview

The **File Organizer** is a Python-based utility that automatically organizes files in a specified directory according to their file extensions.

It creates separate folders for different file categories, including Images, Videos, Documents, Audio, Archives, Data, and Others. The program identifies each file type and moves the files into their respective folders, making file management easier and more organized.

## 2. Source Code Details / Explanation

The project is developed using Python's built-in modules, os and shutil.

The source code is divided into the following components:

**File Categories:** A dictionary defines different file categories and their corresponding extensions.

**Directory Validation:** The os.path.isdir() function checks whether the specified directory exists and is valid.

**Folder Creation:** The os.makedirs() function creates the required category folders if they do not already exist.

**File Identification:** The program checks file extensions to determine the appropriate category for each file.

**File Organization:** The shutil.move() function moves files into their respective folders.

**Uncategorized Files:** Files that do not match any predefined extension are moved into the Others folder.

## 3. Instructions to Run

### Requirements

- Python 3.x

- No external libraries or additional installations are required.

### Execution Steps

1. Clone or download this repository.

2. Open the project folder in a code editor or terminal.

3. Run the following command:
```bash
python file_organizer.py
```
4. Enter the directory path you want to organize when prompted.

5. The program will automatically create category folders and move the files accordingly.

**Note:** Test the program on a sample directory first, as it moves files from their original locations rather than creating copies.

## 4. Output

The program organizes the selected directory into separate folders based on file types.

### Expected Directory Structure
```text
Selected_Directory/
│
├── Images/
├── Videos/
├── Documents/
├── Audio/
├── Archives/
├── Data/
└── Others/
```
Files are automatically moved into the corresponding folders according to their extensions.

### Execution Evidence

Screenshots demonstrating the following are included:

- The original directory containing unorganized files.

- The organized directory after successful execution.

### Before Execution
![Before Organization](Screenshots/before-organization.png)

### After Execution
![After Organization](Screenshots/after-organization.png)
