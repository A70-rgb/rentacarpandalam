import os
import re
import glob

# Search for all HTML files in the project directory
project_dir = r"c:\Users\HP\OneDrive\Desktop\rent_car\RentaCar@Pandalam"
html_files = glob.glob(os.path.join(project_dir, "*.html"))

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # Replace 2024 with 2026 in copyright strings
    content = re.sub(r'©\s*2024', '© 2026', content)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {os.path.basename(filepath)}")
        
print("Copyright year update completed.")
