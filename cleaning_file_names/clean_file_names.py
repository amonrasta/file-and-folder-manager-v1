import os
import re

def clean_filename(filename):
    # Remove file extension
    name = os.path.splitext(filename)[0]
    extension = os.path.splitext(filename)[1]
    
    # Remove special characters, keeping only letters and numbers
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', name)
    
    # Add extension back
    return cleaned + extension.lower()

def main():
    # Use raw string for Windows path to handle backslashes
    folder_path = r"C:/py/cameras/turbo/test/turbo_images"
 
    # Get list of files in directory
    files = os.listdir(folder_path)
    
    print(f"Found {len(files)} files in directory")
    
    for filename in files:
        if os.path.isfile(os.path.join(folder_path, filename)):
            # Get the new filename
            new_filename = clean_filename(filename)
            
            # Get full paths
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, new_filename)
            
            print(f"Processing: {filename}")
            print(f"  New name: {new_filename}")
            
            try:
                os.rename(old_path, new_path)
                print(f"  Successfully renamed to: {new_filename}")
            except Exception as e:
                print(f"  Error: {str(e)}")

if __name__ == "__main__":
    main()