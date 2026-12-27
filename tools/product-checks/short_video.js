// Faceless short video maker. Node + Playwright + ffmpeg. No accounts, no network, no voice.
//   node short_video.js plan.json out.mp4
// plan: {bg, ink, accent, fonts: "file for bold font", scenes: [{sec, title, sub, img, tilt}]}
// Each image slides slowly from top to bottom inside its frame. Text stays inside the area apps leave clear.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), os = require('os'), { spawnSync } = require('child_process');
const [planFile, out] = process.argv.slice(2), plan = JSON.parse(fs.readFileSync(planFile)), dir = path.dirname(path.resolve(planFile)), FPS = 24, W = 1080, H = 1920;
const b64 = f => fs.readFileSync(path.resolve(dir, f)).toString('base64');
const S = plan.scenes.map(s => ({ ...s, img: s.img && `data:image/${s.img.endsWith('png') ? 'png' : 'jpeg'};base64,` + b64(s.img) })), total = S.reduce((a, s) => a + s.sec, 0), N = Math.round(total * FPS);
const html = `<style>@font-face{font-family:V;src:url(data:font/ttf;base64,${b64(plan.font)});font-weight:100 900}*{box-sizing:border-box;margin:0}body{width:${W}px;height:${H}px;background:${plan.bg};color:${plan.ink};font-family:V;overflow:hidden}
.s{position:absolute;inset:0;padding:230px 70px 0;display:none}h1{font-size:104px;line-height:1.04;font-weight:800;letter-spacing:-.03em;text-wrap:balance}h1.big{font-size:150px;margin-top:230px}p{font-size:48px;line-height:1.3;font-weight:600;margin-top:28px;text-wrap:balance}
.w{position:absolute;left:70px;right:70px;bottom:330px;overflow:hidden;border:6px solid ${plan.ink};background:#fff;box-shadow:22px 22px 0 ${plan.accent}}.w img{width:100%;display:block}#b{position:absolute;left:0;top:0;height:14px;background:${plan.accent}}</style><div id="b"></div>` +
  S.map(s => `<div class="s"><h1 class="${s.img ? '' : 'big'}">${s.title}</h1>${s.sub ? `<p>${s.sub}</p>` : ''}${s.img ? `<div class="w"><img src="${s.img}"></div>` : ''}</div>`).join('');
const js = `window.go=t=>{const S=${JSON.stringify(plan.scenes.map(s => s.sec))};document.getElementById('b').style.width=100*t/${total}+'%';let a=0,E=[...document.querySelectorAll('.s')];S.forEach((d,i)=>{const on=t>=a&&(t<a+d||i==S.length-1);E[i].style.display=on?'block':'none';if(on){const u=(t-a)/d,k=Math.min(1,(t-a)/.35),e=1-(1-k)**3;E[i].style.opacity=a?e:1;E[i].style.transform='translateY('+(a?(1-e)*50:0)+'px)';const w=E[i].querySelector('.w');if(w){const m=w.firstChild,top=Math.max(E[i].querySelector('p')?.offsetTop+E[i].querySelector('p')?.offsetHeight||0,E[i].querySelector('h1').offsetTop+E[i].querySelector('h1').offsetHeight)+60,room=${H}-330-top,h=Math.min(room,m.offsetHeight+12);w.style.top=top+'px';w.style.bottom='auto';w.style.height=h+'px';const p=Math.min(1,Math.max(0,(u-.15)/.7));m.style.transform='translateY('+-(m.offsetHeight+12-h)*(p*p*(3-2*p))+'px)'}}a+=d})}`;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'vid')), b = await chromium.launch(), J = 4;
  await Promise.all([...Array(J)].map(async (_, j) => { const p = await b.newPage({ viewport: { width: W, height: H } }); await p.setContent(html); await p.evaluate(js); await p.evaluate(() => Promise.all([document.fonts.ready, document.fonts.load('800 20px V'), ...[...document.images].map(i => i.decode())]));
    for (let f = j; f < N; f += J) { await p.evaluate(t => go(t), f / FPS); await p.screenshot({ path: `${tmp}/${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 }); } }));
  await b.close(); const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', FPS, '-i', `${tmp}/%05d.jpg`, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', out], { stdio: 'inherit' });
  fs.rmSync(tmp, { recursive: true }); console.log(r.status === 0 ? `made ${out}, ${total} seconds` : 'ffmpeg failed'); process.exit(r.status);
})();
