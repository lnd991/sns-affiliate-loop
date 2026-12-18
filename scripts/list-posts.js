const fs = require('fs');
const path = require('path');

const postsDir = path.join(__dirname, '..', 'docs', '_posts');

fs.readdirSync(postsDir)
  .filter(f => f.endsWith('.ha.md'))
  .slice(0, 20)
  .forEach(f => console.log(f));