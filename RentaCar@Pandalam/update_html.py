import os
import re
import glob

# Search for all HTML files in the project directory
project_dir = r"c:\Users\HP\OneDrive\Desktop\rent_car\RentaCar@Pandalam"
html_files = glob.glob(os.path.join(project_dir, "*.html"))

def add_aos(match):
    full_tag = match.group(0)
    tag_name = match.group(1)
    if 'data-aos=' not in full_tag:
        return f"<{tag_name} data-aos=\"fade-up\"{full_tag[len(tag_name)+1:]}"
    return full_tag

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # Inject AOS CSS
    if 'aos.css' not in content:
        content = re.sub(r'(?i)</head>', '    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">\n</head>', content)
        
    # Inject AOS JS
    if 'aos.js' not in content:
        aos_init = """    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        AOS.init({
            once: true,
            duration: 800,
            offset: 50,
        });
    </script>
</body>"""
        content = re.sub(r'(?i)</body>', aos_init, content)

    # Add data-aos attributes to main structural tags if not already present
    content = re.sub(r'(?i)<(section|footer|main)(?:\s+[^>]*)?>', add_aos, content)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {os.path.basename(filepath)}")
        
print("Animation injection completed.")
