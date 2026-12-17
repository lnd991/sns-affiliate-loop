import re
with open('C:/Users/chi/Downloads/loop/ADS.md', 'r', encoding='utf-8') as f:
    content = f.read()
urls = re.findall(r'https://[^\s\`"\'\)<>]+', content)
jd_urls = [u for u in urls if 'jd.com' in u]
daraz_urls = [u for u in urls if 'daraz' in u]
print('JD URLs matched:', jd_urls)
print('Daraz URLs matched:', daraz_urls)