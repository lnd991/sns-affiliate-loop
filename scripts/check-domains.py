with open('C:/Users/chi/Downloads/loop/ADS.md', 'r', encoding='utf-8') as f:
    content = f.read()
import re
urls = re.findall(r'https://[^\s`"\)<>]+', content)
domains = set()
for u in urls:
    m = re.search(r'https://([^/]+)', u)
    if m:
        domains.add(m.group(1))
for d in sorted(domains):
    print(d)
print('jd.com:', 'www.jd.com' in domains)
print('daraz:', 'www.daraz.com.bd' in domains)