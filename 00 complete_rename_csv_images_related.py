import os
import re
import csv

def clean_filename(filename):
    if not filename:
        return ''
    # Remove file extension
    name = os.path.splitext(filename)[0]
    extension = os.path.splitext(filename)[1]
    
    # Remove special characters, keeping only letters and numbers
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', name)
    
    # Add extension back
    return cleaned + extension.lower()

def clean_related(filename):
    if not filename:
        return ''
    # Remove file extension
    name = os.path.splitext(filename)[0]
    extension = os.path.splitext(filename)[1]
    
    # Remove special characters, keeping only letters and numbers
    cleaned = re.sub(r'[^a-zA-Z0-9,]', '', name)
    
    # Add extension back
    return cleaned + extension.lower()

def process_additional_images(additional_images):
    if not additional_images:
        return ''
    
    # Split the string on commas if it contains multiple filenames
    filenames = [x.strip() for x in str(additional_images).split(',')]
    
    # Clean each filename
    cleaned_names = [clean_filename(f) for f in filenames]
    
    # Join back with commas
    return ','.join(cleaned_names)

def main():
    # Get CSV path from user
    csv_path = "magento_import_claude.csv"
    
    # Read the CSV and store its contents
    rows = []
    
    print("\nProcessing CSV file...")
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        
        for row in reader:
            # Clean base_image
            if 'base_image' in row:
                original = row['base_image']
                row['base_image'] = clean_filename(original)
                if original:
                    print(f"Cleaned base_image: {original} -> {row['base_image']}")

            if 'small_image' in row:
                original = row['small_image']
                row['small_image'] = clean_filename(original)
                if original:
                    print(f"Cleaned small_image: {original} -> {row['small_image']}")

            if 'thumbnail_image' in row:
                original = row['thumbnail_image']
                row['thumbnail_image'] = clean_filename(original)
                if original:
                    print(f"Cleaned thumbnail_image: {original} -> {row['thumbnail_image']}")

            if 'swatch_image' in row:
                original = row['swatch_image']
                row['swatch_image'] = clean_filename(original)
                if original:
                    print(f"Cleaned swatch_image: {original} -> {row['swatch_image']}")                        

            if 'related_skus' in row:
                original = row['related_skus']
                row['related_skus'] = clean_related(original)
                if original:
                    print(f"Cleaned base_image: {original} -> {row['related_skus']}")         
            
            # Clean additional_images
            if 'additional_images' in row:
                original = row['additional_images']
                row['additional_images'] = process_additional_images(original)
                if original:
                    print(f"Cleaned additional_images for an entry")
            
            rows.append(row)
    
    # Save updated CSV file
    output_csv = 'cleaned_' + os.path.basename(csv_path)
    with open(output_csv, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"\nUpdated CSV file saved as: {output_csv}")

if __name__ == '__main__':
    main()