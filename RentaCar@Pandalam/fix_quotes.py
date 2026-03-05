import os
import glob

project_dir = r"c:\Users\HP\OneDrive\Desktop\rent_car\RentaCar@Pandalam\core\templates\core"
html_files = glob.glob(os.path.join(project_dir, "*.html"))

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    content = content.replace(' %}""', ' %}"')
    content = content.replace("%}''", "%}'")

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed quotes in: {os.path.basename(filepath)}")

print("Quote fix completed.")
