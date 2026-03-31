import os

def rename_html_extensions_recursive(root_directory="."):
    """
    Recursively rename all .HTML files to .html in directory tree
    """
    renamed_count = 0
    
    for root, dirs, files in os.walk(root_directory):
        for filename in files:
            if filename.endswith(".HTML"):
                old_path = os.path.join(root, filename)
                new_filename = filename[:-5] + ".html"
                new_path = os.path.join(root, new_filename)
                
                try:
                    os.rename(old_path, new_path)
                    print(f"Renamed: {old_path} → {new_path}")
                    renamed_count += 1
                except OSError as e:
                    print(f"Error renaming {old_path}: {e}")
    
    print(f"\nTotal files renamed: {renamed_count}")

rename_html_extensions_recursive("C:/CODE/working_folder/scrape_translated/")
