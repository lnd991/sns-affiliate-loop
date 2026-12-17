const fs=require('fs');
let c=fs.readFileSync('docs/_posts/2026-12-15-iteration-160-desk-static-electricity-tr.md','utf8');
c=c.replace('加湿器の選び方と手入れは[masaüstü tohum cihazı kullanım öncesi kontrolü](/sns-affiliate-loop/2026/12/11/desk-humidifier-checklist/)も参照してください。','[masaüstü tohum cihazı kullanım öncesi kontrolü](/sns-affiliate-loop/2026/12/11/desk-humidifier-checklist/) da incelenebilir.');
c=c.replace('[klavye PCB\'sinin hot swap desteği kontrolü](/sns-affiliate-loop/2026/12/12/keyboard-pcb-hotswap-checklist/)にもまとまっています。','[klavye PCB\'sinin hot swap desteği kontrolü](/sns-affiliate-loop/2026/12/12/keyboard-pcb-hotswap-checklist/) da incelenebilir.');
c=c.replace('は[dizüstü bilgisayar fan temizleyici kullanım öncesi kontrolü](/sns-affiliate-loop/2026/12/12/laptop-fan-cleaner-checklist/)では、分解せずに使える範囲や静電気への注意を整理しています。','[dizüstü bilgisayar fan temizleyici kullanım öncesi kontrolü](/sns-affiliate-loop/2026/12/12/laptop-fan-cleaner-checklist/) da incelenebilir.');
fs.writeFileSync('docs/_posts/2026-12-15-iteration-160-desk-static-electricity-tr.md',c,'utf8');
console.log('done');
