import os
import sys
from pathlib import Path


def list_folders(directory_path, output_file="folder_list.txt"):
    """
    Creates a list of folders (directories) in the specified directory
    and saves them to a text file.

    Args:
        directory_path: Path to the directory to scan
        output_file: Name of the text file to save the list to
    """
    try:
        # Convert to Path object
        directory = Path(directory_path)

        # Check if directory exists
        if not directory.exists():
            print(f"Error: Directory '{directory_path}' does not exist.")
            return

        # Get only folders (not files) at the top level
        folders = [item.name for item in directory.iterdir() if item.is_dir()]

        # Sort alphabetically
        folders.sort()

        # Write to output file
        with open(output_file, "w", encoding="utf-8") as f:
            for folder in folders:
                f.write(f"{folder}\n")

        print(f"Found {len(folders)} folders in '{directory_path}'")
        print(f"Folder list saved to '{output_file}'")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    # If called from command line with argument, use that as the directory path
    if len(sys.argv) > 1:
        dir_path = sys.argv[1]
        list_folders(dir_path)
    else:
        # Default to current directory if no argument provided
        list_folders("./garmin/")
        print(
            "Tip: You can specify a different directory by passing it as an argument:"
        )
        print("     python folder_list.py C:/py/combine_data_sources/garmin")
