with open('templates/course-template.html', 'r', encoding='utf-8') as f:
    content = f.read()

if '<link rel="stylesheet" href="assets/css/premium-course.css">' not in content:
    content = content.replace('</head>', '    <link rel="stylesheet" href="assets/css/premium-course.css">\n</head>')
    with open('templates/course-template.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Template updated.")
else:
    print("Template already updated.")
