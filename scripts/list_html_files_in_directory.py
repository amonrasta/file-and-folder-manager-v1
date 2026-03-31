import os
import sys
from pathlib import Path


def list_html_files(directory_path, output_file="html_files_list.txt"):
    """
    Creates a list of HTML files in the specified directory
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

        # Get HTML files (both .html and .htm extensions)
        html_files = [
            item.name
            for item in directory.iterdir()
            if item.is_file() and item.suffix.lower() in [".html", ".htm"]
        ]

        # Sort alphabetically
        html_files.sort()

        # Write to output file
        with open(output_file, "w", encoding="utf-8") as f:
            for file in html_files:
                f.write(f"{file}\n")

        print(f"Found {len(html_files)} HTML files in '{directory_path}'")
        print(f"HTML file list saved to '{output_file}'")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    # If called from command line with argument, use that as the directory path
    if len(sys.argv) > 1:
        dir_path = sys.argv[1]
        list_html_files(dir_path)
    else:
        # Default to current directory if no argument provided
        list_html_files("./search")
        print(
            "Tip: You can specify a different directory by passing it as an argument:"
        )
        print("     python html_files_list.py C:/path/to/directory")
