const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(800);
const N=parseInt(process.argv[3]), only=process.argv[4]?process.argv[4].split(',').map(Number):null;
for(let i=0;i<N;i++){ if(only&&!only.includes(i))continue;
 await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}), i*1000/30);
 await p.screenshot({path:`frames/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
