const fs=require('fs');
for(const f of ['iteration-169-business-quote-mismatch','iteration-170-business-decline-work','iteration-171-business-first-meeting']){
  const c=fs.readFileSync('docs/_posts/2026-12-15-'+f+'-tr.md','utf8');
  const lines=c.split('\n');
  lines.forEach((l,i)=>{
    if(/[\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FAF]/.test(l))console.log(f+' line '+(i+1)+': '+l.substring(0,80));
  });
}
