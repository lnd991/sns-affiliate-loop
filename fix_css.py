import os
import glob

pattern = '<link rel="stylesheet" href="{{ \'/assets/style.css\' | relative_url }}">'
replacement = '<link rel="stylesheet" href="{{ \'/assets/style.css\' | relative_url }}?v=20261214">'

for filepath in glob.glob('docs/**/*.html', recursive=True):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if pattern in content:
        new_content = content.replace(pattern, replacement)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated: {filepath}")

print("Done!")