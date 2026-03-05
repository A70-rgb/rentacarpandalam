import os
import re
import glob

# Search for all HTML files in the templates directory
project_dir = r"c:\Users\HP\OneDrive\Desktop\rent_car\RentaCar@Pandalam\core\templates\core"
html_files = glob.glob(os.path.join(project_dir, "*.html"))

# We want to replace href="pagename.html" with href="{% url 'pagename' %}"
# and window.location.href='pagename.html' with window.location.href="{% url 'pagename' %}"
# For 'index.html', the name is 'index'. For hyphenated names, 'user-mybooking' -> 'user_mybooking'

def replace_link(match):
    prefix = match.group(1)
    quote = match.group(2)
    page = match.group(3)
    suffix = match.group(4)
    
    # If the page has an anchor tag, or is an absolute HTTP link, skip
    if '#' in page or page.startswith('http') or page == '':
        return match.group(0)
    
    url_name = page.replace('-', '_')
    new_url = f"{{% url '{url_name}' %}}"
    
    return f"{prefix}{quote}{new_url}{quote}{suffix}"

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # Replace href="page.html" or href='page.html'
    content = re.sub(r'(href=)(["\'])([^"\']+)\.html(["\'])', replace_link, content)
    
    # Replace window.location.href='page.html'
    content = re.sub(r'(window\.location\.href=)(["\'])([^"\']+)\.html(["\'])', replace_link, content)
    
    # Wait, some might just be onClick="location.href='...'"
    content = re.sub(r'(location\.href=)(["\'])([^"\']+)\.html(["\'])', replace_link, content)

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated links in: {os.path.basename(filepath)}")

print("HTML links updated to Django format.")
