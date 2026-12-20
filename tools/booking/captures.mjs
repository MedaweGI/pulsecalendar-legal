// node tools/booking/captures.mjs <dossier de profil Chrome> [langues…] (NOTIF=1 : la notification seule) : les quatre écrans de Pulse Booking, dans chaque langue.
// Page du client et confirmation = la vraie page /book/ en démonstration ; notification = les vrais textes de l'app.
import { ouvrir } from './cdp.mjs'; import http from 'node:http'; import { readFileSync, mkdirSync, writeFileSync, existsSync } from 'node:fs'; import { execFileSync } from 'node:child_process'; import { join, extname, dirname } from 'node:path'; import { fileURLToPath } from 'node:url';
const R=join(dirname(fileURLToPath(import.meta.url)),'../..'), APP=process.env.HOME+'/Developer/PulseCalendar/PulseCalendar/', [,,TMP,...SEULES]=process.argv;
const MT={'.html':'text/html','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml'};
const S=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]); if(p.endsWith('/')) p+='index.html'; const f=join(R,p); if(!f.startsWith(R)||!existsSync(f)){r.writeHead(404);return r.end()} r.writeHead(200,{'content-type':MT[extname(f)]||'application/octet-stream'}); r.end(readFileSync(f))}).listen(8793,'127.0.0.1');
// hôte, client, fuseau
const P='Europe/Paris', N={fr:['Camille Martin','Léa Moreau',P],en:['Maya Brooks','Emma Carter','America/Chicago'],de:['Lena Hoffmann','Jonas Weber','Europe/Berlin'],es:['Lucía Romero','Marta Gil','Europe/Madrid'],it:['Giulia Conti','Marco Bianchi','Europe/Rome'],
 'pt-BR':['Marina Costa','Bruna Lima','America/Sao_Paulo'],'pt-PT':['Inês Ferreira','Marta Silva','Europe/Lisbon'],nl:['Sanne de Vries','Emma Bakker','Europe/Amsterdam'],sv:['Elsa Lindberg','Maja Nilsson','Europe/Stockholm'],da:['Freja Holm','Emma Krogh','Europe/Copenhagen'],nb:['Ingrid Dahl','Emma Berg','Europe/Oslo'],fi:['Aino Laine','Emma Niemi','Europe/Helsinki'],
 pl:['Zofia Nowak','Anna Lis','Europe/Warsaw'],cs:['Tereza Dvořák','Anna Malá','Europe/Prague'],sk:['Zuzana Kováč','Anna Malá','Europe/Bratislava'],hu:['Kovács Anna','Nagy Emma','Europe/Budapest'],ro:['Ioana Popescu','Ana Marin','Europe/Bucharest'],hr:['Ivana Horvat','Ana Babić','Europe/Zagreb'],el:['Ελένη Δήμου','Μαρία Νίκα','Europe/Athens'],tr:['Elif Yılmaz','Zeynep Kaya','Europe/Istanbul'],
 ru:['Анна Орлова','Мария Белова','Europe/Moscow'],uk:['Олена Коваль','Марія Бондар','Europe/Kyiv'],ar:['ليلى حسن','سارة علي','Asia/Dubai'],he:['נועה לוי','מאיה כהן','Asia/Jerusalem'],hi:['अनन्या शर्मा','प्रिया सिंह','Asia/Kolkata'],th:['นภา ศรีสุข','มาลี ใจดี','Asia/Bangkok'],vi:['Nguyễn Lan','Trần Mai','Asia/Ho_Chi_Minh'],id:['Dewi Lestari','Sari Putri','Asia/Jakarta'],ms:['Aisyah Rahman','Nurul Huda','Asia/Kuala_Lumpur'],
 ja:['佐藤 美咲','田中 葵','Asia/Tokyo'],ko:['김서연','이지은','Asia/Seoul'],'zh-Hans':['林晓雨','王佳怡','Asia/Shanghai'],'zh-Hant':['林曉雨','王佳怡','Asia/Taipei'],ca:['Laia Puig','Marta Serra','Europe/Madrid']};
const US='24 Market Street, Austin';   // l'anglais s'adresse d'abord aux États-Unis
const C=await ouvrir(TMP), {js,att,c}=C, d='document.getElementById("f").contentDocument', w='document.getElementById("f").contentWindow', J=JSON.stringify;
const vu=s=>att(`!!${d}?.querySelector(${J(s)})`,s), clic=s=>js(`${d}.querySelector(${J(s)}).click()`), pause=n=>new Promise(r=>setTimeout(r,n));
const met=(s,v)=>js(`(()=>{const e=${d}.querySelector(${J(s)});e.value=${J(v)};for(const n of ['input','change'])e.dispatchEvent(new Event(n,{bubbles:true}))})()`);
const haut=(s,m=14)=>js(`(()=>{const e=${d}.querySelector(${J(s)});${w}.scrollTo(0,e.getBoundingClientRect().top+${w}.scrollY-${m})})()`);
async function page(u){await C.aller('http://127.0.0.1:8793/tools/booking/tel.html'); await js(`document.getElementById('f').src=${J(u)}`); await vu('#main .card')}
async function photo(l,n){await js(`document.getElementById('f')?.contentDocument.activeElement?.blur()`); await pause(350); const o=join(R,'assets/screens',l==='en'?'':l); mkdirSync(o,{recursive:true}); const t=join(TMP,'x.png'); await C.image(t);
 execFileSync('sips',['-s','format','jpeg','-s','formatOptions','82','-z','1218','560',t,'--out',join(o,n+'.jpg')],{stdio:'ignore'}); if(l==='en') execFileSync('cp',[join(o,n+'.jpg'),join(o,'en-US',n+'.jpg')])}
for(const [l,[hote,client,tz]] of Object.entries(N)){ if(SEULES.length&&!SEULES.includes(l)) continue; try{
 await c('Emulation.setTimezoneOverride',{timezoneId:tz}); await C.taille(440,956,2); const q=encodeURIComponent;
 const base=`/book/?demo=1&autoConfirm=1&question=0&durations=60&accent=0F766E&ensure=2026-12-29T14:00&lang=${l}&hostName=${q(hote)}${l==='en'?'&place='+q(US):''}`, jour=`(()=>{const b=[...${d}.querySelectorAll('.day')][28];if(b.disabled)throw Error('jour');b.click()})()`, deux=`(()=>{const b=[...${d}.querySelectorAll('.time')].find(x=>/^\\D*(14|2)\\D/.test(x.textContent.normalize('NFKC').replace(/[٠-٩]/g,c=>c.charCodeAt(0)-1632)));if(!b)throw Error('heure');b.click()})()`;
 if(!process.env.NOTIF){ await page(base); await vu('.day'); await js(jour); await js(w+'.scrollTo(0,0)'); await photo(l,'bookingpage');
 const vue=await js(`${d}.documentElement.lang`); if(vue!==l) console.log('langue ?',l,vue);
 await js(deux); await vu('#f-name'); await met('#f-name',client); await met('#f-email','hello@example.com'); await js(`${d}.querySelector('#f-consent').checked=true`); await clic('form button[type=submit]'); await vu('.done'); await js(w+'.scrollTo(0,0)'); await photo(l,'bookingdone');
 await page(base+'&travel=1'); await vu('#f-place'); await met('#f-place',l==='en'?US:await js(`import('/book/i18n/${l}.js').then(m=>(m.default||Object.values(m)[0]).demoPlace)`)); await clic('form button[type=submit]'); await vu('.place'); await js(jour); if(l==='en') await js(`(()=>{const w=${d}.createTreeWalker(${d}.querySelector('.place'),4);while(w.nextNode())if(w.currentNode.data.includes('London'))w.currentNode.data=${J(US)}})()`); await haut('.place'); await photo(l,'bookingtrip'); }
 const T=JSON.parse(execFileSync('plutil',['-convert','json','-o','-',APP+l+'.lproj/Localizable.strings'],{maxBuffer:1e9}));
 await C.aller('http://127.0.0.1:8793/tools/booking/ecran.html'); await js(`(()=>{const L=${J(l)},$=i=>document.getElementById(i);document.documentElement.lang=L;if(['ar','he'].includes(L))document.getElementById('n').dir='rtl';
  const q=new Date(2026,11,29,14).toLocaleString(L,{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'});
  $('d').textContent=new Date(2026,11,21).toLocaleDateString(L,{weekday:'long',day:'numeric',month:'long'}).replace(/^./,x=>x.toLocaleUpperCase(L));
  $('m').textContent=new Intl.RelativeTimeFormat(L,{numeric:'auto'}).format(0,'second');$('a').textContent=${J(T['push.booking.confirmed.title'])};$('p').textContent=${J(T['push.booking.confirmed.body'])}.replace('%1$@',${J(client)}).replace('%2$@',q)})()`);
 await att('[...document.images].every(i=>i.complete&&i.naturalWidth)'); await photo(l,'bookingnotif'); console.log('ok',l);
}catch(e){console.log('ECHEC',l,e.message)} }
C.fin(); S.close(); process.exit(0);
