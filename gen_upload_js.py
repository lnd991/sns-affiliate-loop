import json

with open('test_video_b64.txt', 'r') as f:
    b64 = f.read()

piece_size = 10000
pieces = [b64[i:i+piece_size] for i in range(0, len(b64), piece_size)]
print(f'Total pieces: {len(pieces)}')

js = """const tab = 680213538;
await tools.browse.eval({tab, expression: "window.__uploadBuf = '';"});
"""

for i, piece in enumerate(pieces):
    escaped = json.dumps(piece)
    js += f'await tools.browse.eval({{tab, expression: "window.__uploadBuf += " + {escaped} + ";"}});\n'

js += """
const uploadJs = `
  var b64 = window.__uploadBuf; window.__uploadBuf = '';
  var bin = atob(b64);
  var arr = new Uint8Array(bin.length);
  for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
  var blob = new Blob([arr], {type: "video/mp4"});
  var file = new File([blob], "test_video.mp4", {type: "video/mp4"});
  var input = document.querySelector('input[type="file"]');
  if (!input) return 'no-input';
  var dt = new DataTransfer(); dt.items.add(file);
  input.files = dt.files;
  input.dispatchEvent(new Event('change', {bubbles: true}));
  return 'set:' + input.files.length + ':' + blob.size;
`;

const result = await tools.browse.eval({tab, expression: uploadJs});
console.log('Upload result:', result);
"""

with open('upload_video.js', 'w', encoding='utf-8') as f:
    f.write(js)

print('Generated upload_video.js')