import glob
import re

files = glob.glob('C:/Users/chi/Downloads/loop/docs/_posts/*-ko.md')
fixed = 0

for f in files:
    with open(f, 'rb') as fp:
        raw = fp.read()
    
    # Remove BOM
    if raw.startswith(b'\xef\xbb\xbf'):
        raw = raw[3:]
    
    # Decode with error handling
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        text = raw.decode('utf-8', errors='replace')
    
    # Remove invalid control characters (keep \n, \r, \t)
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    
    # Fix BOM at start if any remained
    if text.startswith('\ufeff'):
        text = text[1:]
    
    # Ensure file starts with ---
    if not text.lstrip().startswith('---'):
        print(f'WARNING: {f} does not start with ---')
    
    with open(f, 'w', encoding='utf-8') as fp:
        fp.write(text)
    
    fixed += 1

print(f'Fixed {fixed} Korean files')