import os

def remove_hyphens_in_filenames(directory='images'):
    # Get a list of all entries in the specified directory
    entries = os.listdir(directory)
    
    for entry in entries:
        old_path = os.path.join(directory, entry)
        
        # Check if it's a file (not a directory)
        if os.path.isfile(old_path):
            # Create a new filename by removing all hyphens
            new_filename = entry.replace('-', '')
            new_path = os.path.join(directory, new_filename)
            
            # If there's actually a difference, rename the file
            if new_filename != entry:
                os.rename(old_path, new_path)
                print(f"Renamed '{entry}' to '{new_filename}'")

if __name__ == '__main__':
    remove_hyphens_in_filenames()
    print("All done!")