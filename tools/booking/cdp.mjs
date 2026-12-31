// Petit pilote de Chrome sans fenêtre : pages, JavaScript, images.
import { spawn } from 'node:child_process'; import { writeFileSync } from 'node:fs';
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
export async function ouvrir(dossier){
  const p=spawn(CH,['--headless=new','--remote-debugging-port=9377','--user-data-dir='+dossier,'--hide-scrollbars','--disable-gpu','--blink-settings=preferredColorScheme='+(process.env.SOMBRE?0:1),'about:blank'],{stdio:'ignore'});
  let t; for(let i=0;i<80&&!t;i++){try{t=(await (await fetch('http://127.0.0.1:9377/json')).json()).find(x=>x.type==='page')}catch{} if(!t) await new Promise(r=>setTimeout(r,150))}
  const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r); let n=0; const at={};
  ws.onmessage=e=>{const m=JSON.parse(e.data); if(at[m.id]){at[m.id](m); delete at[m.id]}};
  const c=(method,params={})=>new Promise((r,j)=>{const id=++n; at[id]=m=>m.error?j(new Error(m.error.message)):r(m.result); ws.send(JSON.stringify({id,method,params}))});
  const js=async x=>{const r=await c('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true}); if(r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description||'js'); return r.result.value};
  const att=async(x,q)=>{for(let i=0;i<120;i++){if(await js(x).catch(()=>false)) return; await new Promise(r=>setTimeout(r,100))} throw new Error('pas vu : '+(q||x))};
  return {c,js,att,
    taille:(w,h,d)=>c('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:d,mobile:false}),
    aller:async u=>{await c('Page.navigate',{url:u}); await att('document.readyState==="complete" && location.href!=="about:blank"')},
    image:async f=>writeFileSync(f,Buffer.from((await c('Page.captureScreenshot',{format:'png'})).data,'base64')),
    fin:()=>{ws.close(); p.kill()}};
}
