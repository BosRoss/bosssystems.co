// Plays one public reel in Instagram's own embed page: plain browser, no login. Stops if a login is asked for. node watch.js ID OUTDIR
// One reel the user sent at a time. Pictures only: the browser does not let a page's sound be recorded, and we do not work around that.
const {chromium}=require('playwright'),fs=require('fs');const [,,id,out]=process.argv;if(!/^[\w-]{5,20}$/.test(id||''))throw 'bad id';fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']}),p=await b.newPage({viewport:{width:480,height:1000},deviceScaleFactor:1.5});
const r=await p.goto(`https://www.instagram.com/reel/${id}/embed/captioned/`,{waitUntil:'domcontentloaded',timeout:30000});await p.waitForTimeout(3500);
fs.writeFileSync(out+'/page.txt',await p.evaluate(()=>document.body.innerText));
await p.locator('video').first().waitFor({state:'attached',timeout:8000}).catch(()=>0);const v=p.locator('video').first();if(!r.ok()||!await v.count()){console.log('STOP: no public player on this page',r.status(),p.url());await p.screenshot({path:out+'/page.png'});return b.close()}
await v.click({timeout:5000}).catch(()=>0);await p.waitForTimeout(1500);
const s=await v.evaluate(async v=>{v.loop=false;try{await v.play()}catch(e){return{e:e.message}}for(let i=0;i<20&&!v.videoWidth;i++)await new Promise(r=>setTimeout(r,250));
 v.pause();v.currentTime=0;await new Promise(r=>setTimeout(r,600));await v.play();return{w:v.videoWidth,d:v.duration}});
console.log(JSON.stringify(s));if(!s.d){await p.screenshot({path:out+'/page.png'});return b.close()}
const end=Math.min(s.d,180),step=Math.max(1,end/36);let n=0;const t0=Date.now();
while((Date.now()-t0)/1000<end+4){const t=await v.evaluate(v=>v.ended?-1:v.currentTime);if(t<0)break;if(t>=n*step){await v.screenshot({path:`${out}/f${String(n).padStart(2,'0')}_${t.toFixed(1)}s.jpg`,type:'jpeg',quality:80}).catch(()=>0);n++}await p.waitForTimeout(150)}
console.log('stills',n);await b.close()})()
