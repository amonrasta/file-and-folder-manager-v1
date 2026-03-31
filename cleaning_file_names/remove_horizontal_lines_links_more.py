import os
from bs4 import BeautifulSoup, Tag
import re

def process_html_file(input_path, output_path):
    # Read the HTML file
    with open(input_path, 'r', encoding='utf-8') as file:
        html_content = file.read()
    
    # Parse HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # 1. Remove horizontal rules
    for hr in soup.find_all('hr'):
        hr.decompose()
    
    # 2. Remove links but keep anchor text
    for a in soup.find_all('a'):
        if '+ More' in a.get_text():
            a.decompose()
        else:
            a.replace_with(a.get_text())
    
    # 3. Remove empty and specific paragraphs
    unwanted_content = [
        '',  # empty paragraphs
        '‹›',
        '×',
        'SHOW MORE',
        'Featured',
        'Photos',
        'Videos',
        '+ More'
    ]
    
    # Remove paragraphs with unwanted content
    for p in soup.find_all('p'):
        text = p.get_text().strip()
        if text in unwanted_content:
            p.decompose()
        elif p.find('a') and not p.get_text().strip():  # Remove empty paragraphs with links
            p.decompose()
    
    # Remove specific empty elements
    for tag in soup.find_all(['p', 'a']):
        if not tag.get_text().strip():
            tag.decompose()
    
    # Remove elements with class 'overflow'
    for element in soup.find_all(class_='overflow'):
        element.decompose()
    
    # 3. Convert checkbox lists to proper HTML lists
    checkbox_pattern = re.compile(r'❏\s+(.+)')
    
    def is_checkbox_list_start(tag):
        return (tag.name == 'p' and 
                tag.find('strong') and 
                'required' in tag.get_text().lower())
    
    def process_checkbox_list(start_tag):
        items = []
        current = start_tag.find_next('p')
        
        # Extract the header text
        header_text = start_tag.get_text().strip()
        
        while current and current.get_text().strip():
            text = current.get_text().strip()
            match = checkbox_pattern.match(text)
            if match:
                items.append(match.group(1))
                next_tag = current.find_next('p')
                current.decompose()
                current = next_tag
            else:
                break
        
        # Create new header and list
        new_header = soup.new_tag('h3')
        new_header.string = header_text
        
        new_list = soup.new_tag('ul')
        for item in items:
            li = soup.new_tag('li')
            li.string = item
            new_list.append(li)
        
        start_tag.replace_with(new_header)
        new_header.insert_after(new_list)
    
    # Find and process checkbox lists
    checkbox_starts = soup.find_all(is_checkbox_list_start)
    for start in checkbox_starts:
        process_checkbox_list(start)
    
    # 4. Remove opening ordered lists before headers
    first_header = soup.find(['h1', 'h2']) or soup.find('p', string=lambda s: s and s.strip().startswith('strong'))
    if first_header:
        current = first_header.previous_element
        elements_to_remove = []
        while current:
            if isinstance(current, Tag) and current.name == 'ol':
                elements_to_remove.extend([current, current.previous_sibling])
                break
            current = current.previous_element
        
        for element in elements_to_remove:
            element.decompose()
    
    # Write the processed HTML
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(str(soup))

def process_directory(input_dir, output_dir):
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Process each HTML file in the input directory
    for filename in os.listdir(input_dir):
        if filename.endswith('.html'):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)
            print(f"Processing {filename}...")
            process_html_file(input_path, output_path)
            print(f"Saved processed file to {output_path}")

# Example usage
if __name__ == "__main__":
    input_directory = "whaler_content_washed"  # Replace with your input directory
    output_directory = "whaler_context"  # Replace with your output directory
    process_directory(input_directory, output_directory)