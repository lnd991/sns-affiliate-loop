import glob
import re
import yaml

files = glob.glob('C:/Users/chi/Downloads/loop/docs/_posts/*-ko.md')
fixed = 0
failed = 0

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
    
    # Try to parse and fix YAML
    parts = text.split('---', 2)
    if len(parts) >= 3:
        fm = parts[1]
        body = parts[2]
        
        # Try to parse and clean the front matter
        lines = fm.split('\n')
        new_fm_lines = []
        for line in lines:
            # Remove invalid control chars from each line
            clean_line = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', line)
            # If line has invalid chars that cause YAML issues, try to salvage key-value
            if ':' in clean_line:
                key, val = clean_line.split(':', 1)
                key = key.strip()
                val = val.strip()
                # Remove non-printable chars from value
                val = re.sub(r'[^\x20-\x7e\u3000-\u30ff\u4e00-\u9fff\u3040-\u309f\u30a0-\u30ff]', '', val)
                # If value is empty or just quotes, provide a placeholder
                if not val or val in ('""', "''"):
                    if key == 'title':
                        val = '"Korean Title"'
                    elif key == 'description':
                        val = '"Korean description"'
                    else:
                        val = '""'
                new_fm_lines.append(f'{key}: {val}')
            else:
                new_fm_lines.append(clean_line)
        
        new_fm = '\n'.join(new_fm_lines)
        new_text = '---\n' + new_fm + '\n---\n' + parts[2]
        
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(new_text)
        fixed += 1
    else:
        failed += 1
        print(f'Could not parse: {f}')

print(f'Fixed: {fixed}, Failed: {failed}')