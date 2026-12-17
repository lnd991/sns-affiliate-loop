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
    
    parts = text.split('---', 2)
    if len(parts) >= 3:
        fm = parts[1]
        body = parts[2]
        
        # Parse the front matter line by line and properly quote values
        lines = fm.split('\n')
        new_fm_lines = []
        for line in lines:
            line = line.rstrip()
            if not line.strip():
                new_fm_lines.append(line)
                continue
            
            # Check if line has key: value format
            match = re.match(r'^(\s*)(\w+):\s*(.*)$', line)
            if match:
                indent, key, val = match.groups()
                val = val.strip()
                # Remove surrounding quotes if present
                if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                    val = val[1:-1]
                # Escape any special YAML characters and quote the value
                val = val.replace('\\', '\\\\').replace('"', '\\"')
                # Quote all string values
                new_fm_lines.append(f'{indent}{key}: "{val}"')
            else:
                new_fm_lines.append(line)
        
        new_fm = '\n'.join(new_fm_lines)
        new_text = '---\n' + new_fm + '\n---\n' + parts[2]
        
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(new_text)
        fixed += 1
    else:
        failed += 1
        print(f'Could not parse: {f}')

print(f'Fixed: {fixed}, Failed: {failed}')