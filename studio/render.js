// node render.js arbeitsordner still t1 t2 ... | node render.js arbeitsordner video
const{chromium}=require('/opt/node22/lib/node_modules/playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const dir=path.resolve(process.argv[2]),mode=process.argv[3],tl=JSON.parse(fs.readFileSync(dir+'/tl.json')),F=30,N=Math.round(tl.dur*F);
let err=0;const b=await chromium.launch({args:['--allow-file-access-from-files']});
const mk=async()=>{const p=await b.newPage();p.on('pageerror',e=>{err=1;console.log('FEHLER',e.message)});await p.goto('file://'+__dirname+'/szenen.html?d='+encodeURIComponent(dir));await p.waitForFunction('window.ready');return p};
const get=async(p,t)=>Buffer.from((await p.evaluate(t=>go(t),t)).split(',')[1],'base64');
if(mode=='still'){const p=await mk();let i=0;fs.rmSync(dir+'/st',{recursive:true,force:true});fs.mkdirSync(dir+'/st');
 // ohne Zeiten: je Szene ein Bild kurz vor Schluss
 const ts=process.argv.length>4?process.argv.slice(4).map(Number):tl.scenes.map(s=>s.end-.35);
 for(const t of ts)fs.writeFileSync(`${dir}/st/${String(i++).padStart(3,'0')}.jpg`,await get(p,t))}
else{const K=4;await Promise.all([...Array(K)].map(async(_,k)=>{const p=await mk(),a=Math.floor(N*k/K),z=Math.floor(N*(k+1)/K);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',`${dir}/seg${k}.mp4`],{stdio:['pipe','inherit','inherit']});
 for(let i=a;i<z;i++)if(!ff.stdin.write(await get(p,i/F)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();await new Promise((r,j)=>ff.on('close',c=>c?j('ffmpeg '+c):r()))}))}
await b.close();process.exit(err)})().catch(e=>{console.error(e);process.exit(1)});
