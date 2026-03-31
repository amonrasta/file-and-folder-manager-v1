import os
import re

folder_path = 'body_content_en'  # Current directory - change this to your folder path if different

def clean_filename(filename):

    # Keep only letters, numbers, and .html extension
    name, ext = os.path.splitext(filename)
    clean_name = re.sub(r'[^a-zA-Z0-9]', '', name)
    return clean_name + ext

for filename in os.listdir(folder_path):
    if filename.endswith('.html'):
        new_filename = clean_filename(filename)
        if new_filename != filename:
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, new_filename)
            os.rename(old_path, new_path)
            print(f'Renamed: {filename} -> {new_filename}')