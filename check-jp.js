const fs=require('fs');
for(const f of ['iteration-170-business-decline-work','iteration-171-business-first-meeting']) {
  const c=fs.readFileSync('docs/_posts/2026-12-15-'+f+'-tr.md','utf8');
  const j=c.match(/[\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FAF]/g);
  if(j)console.log(f+': '+j.length+' Japanese chars');
  else console.log(f+': OK');
}
