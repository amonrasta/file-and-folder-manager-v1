import os
import re

folder_path = 'body_content_es'

def remove_description(filename):
    return filename.replace('_description', '')

def clean_filename(filename):
    name, ext = os.path.splitext(filename)
    clean_name = re.sub(r'[^a-zA-Z0-9]', '', name)
    return clean_name + ext

def handle_duplicates(filepath):
    if not os.path.exists(filepath):
        return filepath
    
    name, ext = os.path.splitext(filepath)
    counter = 1
    while os.path.exists(filepath):
        filepath = f"{name}-{counter}{ext}"
        counter += 1
    return filepath

# First pass: Remove '_description'
for filename in os.listdir(folder_path):
    if filename.endswith('.html'):
        new_filename = remove_description(filename)
        if new_filename != filename:
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, new_filename)
            os.rename(old_path, new_path)
            print(f'Removed description: {filename} -> {new_filename}')

# Second pass: Clean special characters and handle duplicates
for filename in os.listdir(folder_path):
    if filename.endswith('.html'):
        clean_name = clean_filename(filename)
        if clean_name != filename:
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, clean_name)
            new_path = handle_duplicates(new_path)
            os.rename(old_path, new_path)
            print(f'Cleaned and handled duplicates: {filename} -> {os.path.basename(new_path)}')