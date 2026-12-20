const { chromium } = require('playwright'); const fs=require('fs'); const SM='/tmp/claude-0/s/038072444037/scratchpad/sm';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
  for (const id of JSON.parse(fs.readFileSync(SM+'/ids.json'))) {
    await p.goto('file://'+SM+'/'+id+'.html'); await p.waitForTimeout(300);
    const over = await p.evaluate(()=>{const pn=document.querySelector('.pn').getBoundingClientRect(),ft=document.querySelector('.ft').getBoundingClientRect(),t=document.querySelector('.pn p.t').getBoundingClientRect();return Math.round(ft.top-t.bottom)});
    await p.screenshot({path:`/home/user/neueWebseite/social/${id}.png`}); console.log(id,'Abstand Text-Fußzeile',over);
  }
  await b.close();
})();
