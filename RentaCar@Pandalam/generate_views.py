import os
import glob

html_files = glob.glob('*.html')
pages = [f.replace('.html', '') for f in html_files]

views_code = "from django.shortcuts import render\n\n"
for page in pages:
    context = "'about'" if page == 'about' else "'index'" if page == 'index' else f"'{page}'"
    func_name = page.replace('-', '_')
    views_code += f"def {func_name}(request):\n    return render(request, 'core/{page}.html', {{'page': {context}}})\n\n"

urls_code = "from django.urls import path\nfrom . import views\n\nurlpatterns = [\n"
urls_code += "    path('', views.index, name='index'),\n"
for page in pages:
    if page != 'index':
        func_name = page.replace('-', '_')
        urls_code += f"    path('{page}/', views.{func_name}, name='{func_name}'),\n"
urls_code += "]\n"

with open('core/views.py', 'w') as f:
    f.write(views_code)

with open('core/urls.py', 'w') as f:
    f.write(urls_code)

print("views.py and urls.py generated successfully.")
