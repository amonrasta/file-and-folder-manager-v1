import os

folder_path = 'body_en'  # Current directory - change this to your folder path if different

for filename in os.listdir(folder_path):
    if filename.startswith('transformed_') and filename.endswith('.html'):
        new_filename = filename.replace('transformed_', '')
        old_path = os.path.join(folder_path, filename)
        new_path = os.path.join(folder_path, new_filename)
        os.rename(old_path, new_path)
        print(f'Renamed: {filename} -> {new_filename}')