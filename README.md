# Python File Organizer

## Overview

A Python-based file automation system that performs common file management and cleanup tasks using the built-in `os` and `shutil` modules. The application provides an interactive, menu-driven command-line interface with comprehensive error handling, console output summaries, and persistent operation logging.

---

## Features

### 1. List Present Files
Scans and displays all files in the source folder along with their sizes in bytes, helping you see the contents of your directory before executing any operation.

### 2. Rename Files
Sequentially renames all files inside the source folder to a standard format (e.g., `File1.txt`, `File2.pdf`, `File3.png`) while keeping their original extensions. Files already matching the target name are automatically skipped to prevent redundant renaming.

### 3. Sort/Organize Files
Organizes files by moving or copying them into category subfolders inside the destination folder. You can choose whether to **Move** or **Copy** the files at runtime.

The grouping categories include:
- `images/`: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.svg`, `.webp`
- `documents/`: `.txt`, `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, `.csv`, `.md`
- `videos/`: `.mp4`, `.mkv`, `.avi`, `.mov`, `.wmv`, `.flv`, `.webm`
- `audio/`: `.mp3`, `.wav`, `.aac`, `.ogg`, `.flac`, `.m4a`
- `archives/`: `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
- `others/`: any unrecognized file extension

### 4. Delete Empty Files
Scans the source folder and automatically deletes any file that occupies 0 bytes of disk space.

### 5. Count Files
Quickly counts and displays the total number of files (excluding subfolders) in the source directory.

### 6. Search Files by Name
Performs a case-insensitive search for files whose names contain a given keyword or substring.

### 7. Logging & Operation Summaries
Every operation is appended to `logs/operations.log` with a timestamp and severity level. Each action also prints a summary to the console (e.g., files processed, files skipped, errors encountered), and that same summary is written to the log file.

---

## Folder Structure

```text
pythontask1/
├── main.py                # App entry point, menu CLI
├── file_manager.py        # Implementation of all file operations
├── logger.py              # Logging configuration
├── README.md              # Project documentation
├── .gitignore              # Files/folders excluded from version control
├── logs/
│   └── operations.log     # Auto-generated log of all operations
├── sample_folder/         # Source folder containing the files to organize
└── sorted_files/           # Destination folder for sorted/categorized files
```

> `logs/` and `sorted_files/` are created automatically the first time you run the program. Only `sample_folder/` needs to be populated manually with test files beforehand.

---

## How to Run

1. Clone or download this repository.
2. Navigate to the project folder:
```bash
   cd PyFileOrganizer
```
3. Run the program:
```bash
   python main.py
```

> Note: `sample_folder/` already contains sample files to test with. The `logs/` and `sorted_files/` folders are included but will be regenerated automatically if deleted.
---

## Sample Menu Interface

```text
     PYTHON FILE AUTOMATION SYSTEM

1. Rename Files
2. Sort Files by Type (Move or Copy)
3. Delete Empty Files
4. Count Files
5. Search Files by Name
6. List Present Files
7. Exit
```

---

## Technologies Used

- Python 3
- `os` module — file system operations
- `shutil` module — moving/copying files
- `logging` module — persistent operation logs
- Exception handling — graceful error recovery for every operation

---

## Author
Biyyala Kshethra