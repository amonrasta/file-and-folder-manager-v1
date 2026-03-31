import os

directory = "C:/python/combine/main_site/second_input"  # Replace with your directory path

for filename in os.listdir(directory):
    if filename.startswith("formatted_") and filename.endswith("_clean.html"):
        # Get the middle part (the actual product code)
        product_code = filename[10:-11]  # Remove "formatted_" and "_clean.html"
        new_name = f"{product_code}_description.html"
        
        old_path = os.path.join(directory, filename)
        new_path = os.path.join(directory, new_name)
        
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_name}")