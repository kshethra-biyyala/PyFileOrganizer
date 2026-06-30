"""
1. rename_files()        -> Rename every file as File1, File2...
2. sort_files()           -> Move or copy files into category folders (images, documents, videos, etc.)
3. delete_empty_files()   -> Delete files that are 0 bytes
4. count_files()          -> Count total files in the source folder
5. search_files()         -> Search for a file by name (case-insensitive)

Each function:
- Uses os/shutil to do the real work
- Wraps everything in try/except so one bad file doesn't crash the program
- Calls write_log() on success and write_error() on failure
- Prints and logs a summary after each operation
"""

import os
import shutil

from logger import write_log, write_error

# Folder we operate on (unorganised files)
SOURCE_FOLDER = "sample_folder"

# Folder with sorted files (organized into category subfolders)
DESTINATION_FOLDER = "sorted_files"

# File categories dictionary mapping extension groups to destination subfolders
FILE_CATEGORIES = {
    "images": ["jpg", "jpeg", "png", "gif", "bmp", "tiff", "svg", "webp"],
    "documents": ["txt", "pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "csv", "md"],
    "videos": ["mp4", "mkv", "avi", "mov", "wmv", "flv", "webm"],
    "audio": ["mp3", "wav", "aac", "ogg", "flac", "m4a"],
    "archives": ["zip", "rar", "7z", "tar", "gz"],
}


def rename_files():
    """
    Renames every file inside SOURCE_FOLDER to File1, File2, File3...
    while keeping each file's original extension.
    """
    try:
        if not os.path.exists(SOURCE_FOLDER):
            print(f"Error: Source folder '{SOURCE_FOLDER}' does not exist.")
            write_error(f"Source folder '{SOURCE_FOLDER}' does not exist when renaming.")
            return

        files = os.listdir(SOURCE_FOLDER)
        count = 1  # Counter used to build new file names
        renamed_count = 0
        skipped_count = 0

        for file in files:
            old_path = os.path.join(SOURCE_FOLDER, file)

            # Skip subfolders, only rename actual files
            if os.path.isfile(old_path):
                # Split "notes.txt" into ("notes", ".txt")
                name, extension = os.path.splitext(file)
                new_name = f"File{count}{extension}"
                new_path = os.path.join(SOURCE_FOLDER, new_name)

                # Skip renaming if the name is already the target name (to avoid issues)
                if file == new_name:
                    skipped_count += 1
                    count += 1
                    continue

                os.rename(old_path, new_path)
                print(f"{file} -> {new_name}")
                write_log(f"Renamed {file} to {new_name}")
                renamed_count += 1
                count += 1
            else:
                skipped_count += 1

        summary = f"Summary: Renamed {renamed_count} files successfully. {skipped_count} items skipped."
        print(f"\n{summary}")
        write_log(summary)

    except Exception as e:
        print("Error:", e)
        write_error(str(e))


def sort_files(action="move"):
    """
    Moves or copies every file from SOURCE_FOLDER into a category subfolder of
    DESTINATION_FOLDER named after its file type.
    Example: report.pdf -> sorted_files/documents/report.pdf
    Files with unknown extensions go into a folder called "others".
    """
    try:
        if not os.path.exists(SOURCE_FOLDER):
            print(f"Error: Source folder '{SOURCE_FOLDER}' does not exist.")
            write_error(f"Source folder '{SOURCE_FOLDER}' does not exist when sorting.")
            return

        action = action.lower().strip()
        if action not in ["move", "copy"]:
            action = "move"

        files = os.listdir(SOURCE_FOLDER)
        success_count = 0
        skipped_count = 0
        error_count = 0

        for file in files:
            source_path = os.path.join(SOURCE_FOLDER, file)

            if os.path.isfile(source_path):
                # os.path.splitext(file)[1] returns ".pdf" -> strip the dot with [1:]
                extension = os.path.splitext(file)[1][1:].lower()
                
                # Determine matching category
                category = "others"
                for cat_name, ext_list in FILE_CATEGORIES.items():
                    if extension in ext_list:
                        category = cat_name
                        break

                folder = os.path.join(DESTINATION_FOLDER, category)

                # Create the destination subfolder if it doesn't exist
                os.makedirs(folder, exist_ok=True)
                destination = os.path.join(folder, file)

                try:
                    if action == "move":
                        shutil.move(source_path, destination)
                        print(f"Moved: {file} -> {category}/")
                    else:  # copy
                        shutil.copy2(source_path, destination)
                        print(f"Copied: {file} -> {category}/")
                    success_count += 1
                except Exception as file_e:
                    print(f"Failed to process {file}: {file_e}")
                    write_error(f"Failed to {action} {file}: {file_e}")
                    error_count += 1
            else:
                skipped_count += 1

        action_past = "Moved" if action == "move" else "Copied"
        summary = f"Summary: Successfully {action_past.lower()} {success_count} files to sorted categories. {skipped_count} folders/items skipped. {error_count} errors occurred."
        print(f"\n{summary}")
        write_log(summary)

    except Exception as e:
        print("Error:", e)
        write_error(str(e))


def delete_empty_files():
    """
    Deletes any file inside SOURCE_FOLDER whose size is 0 bytes.
    """
    try:
        if not os.path.exists(SOURCE_FOLDER):
            print(f"Error: Source folder '{SOURCE_FOLDER}' does not exist.")
            write_error(f"Source folder '{SOURCE_FOLDER}' does not exist when deleting empty files.")
            return

        files = os.listdir(SOURCE_FOLDER)
        deleted = 0  # Counter for how many files were removed
        skipped_count = 0

        for file in files:
            path = os.path.join(SOURCE_FOLDER, file)

            if os.path.isfile(path):
                # getsize returns size in bytes; 0 means the file is empty
                if os.path.getsize(path) == 0:
                    os.remove(path)
                    print(f"Deleted empty file: {file}")
                    deleted += 1
                else:
                    skipped_count += 1
            else:
                skipped_count += 1

        summary = f"Summary: Deleted {deleted} empty files successfully. {skipped_count} non-empty files or directories kept."
        print(f"\n{summary}")
        write_log(summary)

    except Exception as e:
        print(e)
        write_error(str(e))


def count_files():
    """
    Counts and prints how many files (not folders) exist in SOURCE_FOLDER.
    """
    try:
        if not os.path.exists(SOURCE_FOLDER):
            print(f"Error: Source folder '{SOURCE_FOLDER}' does not exist.")
            write_error(f"Source folder '{SOURCE_FOLDER}' does not exist when counting files.")
            return

        files = os.listdir(SOURCE_FOLDER)
        total = 0

        for file in files:
            if os.path.isfile(os.path.join(SOURCE_FOLDER, file)):
                total += 1

        summary = f"Summary: Counted {total} total files in the source folder."
        print(f"\n{summary}")
        write_log(summary)

    except Exception as e:
        print(e)
        write_error(str(e))


def search_files(search_query):
    """
    Searches for files in SOURCE_FOLDER whose names contain search_query (case-insensitive).
    """
    try:
        if not os.path.exists(SOURCE_FOLDER):
            print(f"Error: Source folder '{SOURCE_FOLDER}' does not exist.")
            write_error(f"Source folder '{SOURCE_FOLDER}' does not exist when searching files.")
            return

        search_query = search_query.strip().lower()
        if not search_query:
            print("Error: Search query cannot be empty.")
            return

        files = os.listdir(SOURCE_FOLDER)
        found_files = []

        print(f"\nSearching for '{search_query}' in '{SOURCE_FOLDER}':\n")
        for file in files:
            path = os.path.join(SOURCE_FOLDER, file)
            if os.path.isfile(path) and search_query in file.lower():
                found_files.append(file)
                print(f"[FOUND] {file}")

        summary = f"Summary: Search for '{search_query}' complete. Found {len(found_files)} matching file(s)."
        print(f"\n{summary}")
        write_log(summary)

    except Exception as e:
        print("Error:", e)
        write_error(str(e))


def list_present_files():
    """
    Lists and prints all files present inside SOURCE_FOLDER with their sizes.
    """
    try:
        if not os.path.exists(SOURCE_FOLDER):
            print(f"Error: Source folder '{SOURCE_FOLDER}' does not exist.")
            write_error(f"Source folder '{SOURCE_FOLDER}' does not exist when listing files.")
            return

        files = os.listdir(SOURCE_FOLDER)
        file_list = []
        folder_list = []

        for file in files:
            path = os.path.join(SOURCE_FOLDER, file)
            if os.path.isfile(path):
                size = os.path.getsize(path)
                file_list.append((file, size))
            else:
                folder_list.append(file)

        if not file_list and not folder_list:
            print(f"\nFolder '{SOURCE_FOLDER}' is empty.")
        else:
            if file_list:
                print(f"\nFiles inside '{SOURCE_FOLDER}':")
                for name, size in file_list:
                    print(f" - {name} ({size} bytes)")
            if folder_list:
                print(f"\nSubfolders inside '{SOURCE_FOLDER}':")
                for name in folder_list:
                    print(f" - {name}/")

        summary = f"Summary: Listed {len(file_list)} files and {len(folder_list)} directories in '{SOURCE_FOLDER}'."
        print(f"\n{summary}")
        write_log(summary)

    except Exception as e:
        print("Error:", e)
        write_error(str(e))

