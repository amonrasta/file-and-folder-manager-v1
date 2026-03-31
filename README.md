# File Manager Toolkit

A desktop GUI toolkit for bulk file and folder management — rename files, clean filenames, analyze directory structures, and manage SKU mappings.

## Overview

The main application is `gui_file_manager_app.py` — a standalone tkinter GUI that directly modifies files on disk. No server or browser required.

## Features

### File Renaming
- Remove prefixes or suffixes from filenames
- Clean special characters from filenames
- SKU mapping rename (supports upperclean, lowercase, Windows-safe variants)
- Rename files by extension

### Directory Analysis
- Generate visual directory tree diagrams
- List files by extension
- List all folders in a directory
- Directory structure checks

### Text / Filename Cleaning
- Remove special characters
- Remove hyphens
- Strip `transformed_` prefixes
- Clean horizontal lines, links, and formatting from text

### Batch Operations
- Rename image files in bulk
- Folder renaming via mapping rules
- CSV/image rename workflow (`00 complete_rename_csv_images_related.py`)

## Usage

Run the GUI directly — no installation required beyond Python 3 with tkinter (included in standard Python):

```bash
python3 gui_file_manager_app.py
```

The GUI opens with tabs for each operation. Select a directory, configure options, preview changes, then apply.

## Project Structure

```
file_and_folder_manager/
├── gui_file_manager_app.py                    # Main GUI application
├── rename_file_extensions.py                  # Rename .HTML -> .html recursively
├── 00 complete_rename_csv_images_related.py   # CSV + image batch rename workflow
├── README.md
│
├── scripts/                                   # Helper scripts
│   ├── directory_structure_contents_diagram.py
│   ├── directory_check.py
│   ├── folder_renamer.py
│   ├── list_folders_in_directory.py
│   ├── list_html_files_in_directory.py
│   ├── remove_filename_prrefix.py
│   ├── rename_images_folder.py
│   └── master_sku_sanitization_map.txt        # SKU name mapping rules
│
├── cleaning_file_names/                       # Standalone cleaning scripts
│   ├── clean_file_names.py
│   ├── remove_special_characters.py
│   ├── remove_special_chars_description.py
│   ├── remove_prefix_file_name.py
│   ├── remove_hyphen.py
│   ├── remove_transformed_filename.py
│   └── remove_horizontal_lines_links_more.py
│
└── edit_filenames/
    └── remove_prefix_all_filetypes_with_preview/
        └── remove_filename_prrefix.py         # Prefix removal with preview
```

## SKU Mapping

For SKU mapping operations, the `master_sku_sanitization_map.txt` file defines name transformations:

```
# Lines starting with # are comments
original_name: original -> lowercase -> windows_safe
```

## Requirements

- Python 3.6+
- tkinter (included with standard Python)
- No external dependencies required for the GUI

For individual helper scripts, only the Python standard library is used.
