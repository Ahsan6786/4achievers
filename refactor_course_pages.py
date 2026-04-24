import os
import glob
import json
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, 'templates')
DATA_DIR = os.path.join(BASE_DIR, 'data')

os.makedirs(TEMPLATES_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

CITIES = ["noida", "delhi", "gurgaon", "ghaziabad", "greater-noida", 
          "bangalore", "chandigarh", "dehradun", "indore", "mohali", "mumbai"]

html_files = glob.glob(os.path.join(BASE_DIR, '*-in-*.html'))
html_files = [f for f in html_files if not f.startswith(os.path.join(BASE_DIR, 'components'))]

courses_data = {}

def extract_content(html):
    data = {}
    
    title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE | re.DOTALL)
    data['meta_title'] = title_match.group(1).strip() if title_match else ""
    
    desc_match = re.search(r'<meta name="description" content="(.*?)">', html, re.IGNORECASE | re.DOTALL)
    data['meta_description'] = desc_match.group(1).strip() if desc_match else ""
    
    h1_match = re.search(r'(<h1[^>]*>.*?</h1>)', html, re.IGNORECASE | re.DOTALL)
    data['h1'] = h1_match.group(1).strip() if h1_match else ""
    
    hero_desc_match = re.search(
        r'(<div[^>]*class="[^"]*space-y-2 text-slate-600[^"]*"[^>]*>.*?</div>)', 
        html, re.IGNORECASE | re.DOTALL
    )
    data['description'] = hero_desc_match.group(1).strip() if hero_desc_match else ""
    
    first_section_end = html.find('</section>')
    footer_start = html.find('<footer class="bg-[#0f172a]')
    
    if first_section_end != -1 and footer_start != -1:
        start_idx = first_section_end + len('</section>')
        course_text = html[start_idx:footer_start].strip()
        data['course_specific_text'] = course_text
    else:
        data['course_specific_text'] = ""
        
    return data

processed_count = 0
base_noida_html = None
base_filepath = None

# First build JSON
for filepath in html_files:
    filename = os.path.basename(filepath)
    name_without_ext = filename[:-5]
    
    matched_city = None
    for city in CITIES:
        if name_without_ext.endswith(f"-in-{city}"):
            matched_city = city
            break
            
    if not matched_city:
        continue
        
    course_slug = name_without_ext[: -(len(matched_city) + 4)]
    
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        html_content = f.read()
        
    if course_slug == 'aws-solution-architect-associate-training' and matched_city == 'noida':
        base_noida_html = html_content
        base_filepath = filepath
        
    content_data = extract_content(html_content)
    
    if course_slug not in courses_data:
        courses_data[course_slug] = {}
        
    courses_data[course_slug][matched_city] = content_data
    processed_count += 1

json_path = os.path.join(DATA_DIR, 'courses.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(courses_data, f, ensure_ascii=False)

if not base_noida_html:
    for filepath in html_files:
        if filepath.endswith('-in-noida.html'):
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                base_noida_html = f.read()
            break

if base_noida_html:
    template_html = base_noida_html
    
    template_html = re.sub(r'<title>.*?</title>', '<title id="dyn-title"></title>', template_html, flags=re.IGNORECASE | re.DOTALL)
    template_html = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" id="dyn-meta-desc" content="">', template_html, flags=re.IGNORECASE | re.DOTALL)
    template_html = re.sub(r'<h1[^>]*>.*?</h1>', '<div id="dyn-h1"></div>', template_html, flags=re.IGNORECASE | re.DOTALL)
    template_html = re.sub(r'<div[^>]*class="[^"]*space-y-2 text-slate-600[^"]*"[^>]*>.*?</div>', '<div id="dyn-desc"></div>', template_html, flags=re.IGNORECASE | re.DOTALL)
    
    first_section_end = template_html.find('</section>')
    footer_start = template_html.find('<footer class="bg-[#0f172a]')
    
    if first_section_end != -1 and footer_start != -1:
        start_idx = first_section_end + len('</section>')
        new_template = template_html[:start_idx] + '\n<div id="dyn-course-specific-text"></div>\n' + template_html[footer_start:]
        template_html = new_template
        
    js_script = """
<script>
document.addEventListener("DOMContentLoaded", function() {
    const urlParams = new URLSearchParams(window.location.search);
    const course = urlParams.get('course');
    const city = urlParams.get('city');
    
    if (course && city) {
        fetch('/data/courses.json')
            .then(res => res.json())
            .then(data => {
                if (data[course] && data[course][city]) {
                    const content = data[course][city];
                    
                    if (document.getElementById('dyn-title')) {
                        document.getElementById('dyn-title').innerText = content.meta_title;
                    }
                    if (document.getElementById('dyn-meta-desc')) {
                        document.getElementById('dyn-meta-desc').setAttribute('content', content.meta_description);
                    }
                    if (document.getElementById('dyn-h1')) {
                        document.getElementById('dyn-h1').outerHTML = content.h1;
                    }
                    if (document.getElementById('dyn-desc')) {
                        document.getElementById('dyn-desc').outerHTML = content.description;
                    }
                    if (document.getElementById('dyn-course-specific-text')) {
                        document.getElementById('dyn-course-specific-text').outerHTML = content.course_specific_text;
                    }
                }
            })
            .catch(err => console.error("Error loading course data:", err));
    }
});
</script>
"""
    template_html = template_html.replace('</body>', js_script + '\n</body>')
    
    template_path = os.path.join(TEMPLATES_DIR, 'course-template.html')
    with open(template_path, 'w', encoding='utf-8') as f:
        f.write(template_html)

# Create redirects
for filepath in html_files:
    filename = os.path.basename(filepath)
    name_without_ext = filename[:-5]
    
    matched_city = None
    for city in CITIES:
        if name_without_ext.endswith(f"-in-{city}"):
            matched_city = city
            break
            
    if not matched_city:
        continue
        
    course_slug = name_without_ext[: -(len(matched_city) + 4)]
    
    redirect_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta http-equiv="refresh" content="0; url=/templates/course-template.html?course={course_slug}&city={matched_city}">
    <title>Redirecting...</title>
</head>
<body>
    <p>Redirecting to <a href="/templates/course-template.html?course={course_slug}&city={matched_city}">course page</a>...</p>
</body>
</html>"""

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(redirect_html)
