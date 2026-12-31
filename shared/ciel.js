/* Le ciel de la page Météo de l'app, calculé en direct (WebGL2). Chargé par shared/meteo.js. */
(function () {
"use strict";
// Ciel naturel calculé en direct (WebGL2, transposable en Metal) : lumière, nuages en volume,
// pluie, neige, étoiles et lune. Aucun paysage.
const HEAD = `#version 300 es
precision highp float; precision highp int; precision highp sampler3D;
uniform sampler2D N; uniform vec2 R; uniform float T,Z,HO;
vec3 ray(vec2 uv){ return normalize(vec3((uv.x-.5)*R.x/R.y*Z,uv.y*Z+HO,1.)); }
vec2 kv(vec2 uv){ return vec2(uv.x,(uv.y*Z+HO)/1.25); }
float hh(ivec2 p){ return texelFetch(N,p&255,0).r; }
vec4 h4(vec2 p){ return texelFetch(N,ivec2(floor(p))&255,0); }
vec3 noised(vec2 x){ ivec2 i=ivec2(floor(x)); vec2 f=fract(x),u=f*f*f*(f*(f*6.-15.)+10.),du=30.*f*f*(f*(f-2.)+1.);
 float a=hh(i),b=hh(i+ivec2(1,0)),c=hh(i+ivec2(0,1)),d=hh(i+ivec2(1,1));
 return vec3(a+(b-a)*u.x+(c-a)*u.y+(a-b-c+d)*u.x*u.y,du*(vec2(b-a,c-a)+(a-b-c+d)*u.yx)); }
float vn(vec2 p){ return noised(p).x; }
const mat2 M=mat2(.8,-.6,.6,.8);
float fbm(vec2 p){ float a=0.,b=.5; for(int i=0;i<5;i++){ a+=b*vn(p); p=M*p*2.03; b*=.5; } return a; }
`;
const VS = '#version 300 es\nin vec2 p; out vec2 uv; void main(){ uv=p*.5+.5; gl_Position=vec4(p,0.,1.); }';

// 3. Ciel : diffusion de la lumière dans l'atmosphère.
const F_SKY = HEAD + `
in vec2 uv; out vec4 o; uniform vec3 S;
const vec3 bR=vec3(5.8,13.5,33.1)*1e-3,bO=vec3(.65,1.881,.085)*1e-3; const float bM=5.e-3,RE=6371.,RA=6431.;
vec2 sph(vec3 o,vec3 d,float r){ float b=dot(o,d),c=dot(o,o)-r*r,h=b*b-c; if(h<0.) return vec2(1.,-1.); h=sqrt(h); return vec2(-b-h,-b+h); }
vec3 den(float h){ return vec3(exp(-h/8.),exp(-h/1.2),max(0.,1.-abs(h-25.)/15.)); }
vec3 sky(vec3 rd,vec3 sd){ vec3 p0=vec3(0.,RE+.6,0.); float tm=sph(p0,rd,RA).y,dt=tm/18.; vec3 od=vec3(0.),sr=vec3(0.),sm=vec3(0.);
 for(int i=0;i<18;i++){ vec3 p=p0+rd*dt*(float(i)+.5); vec3 d=den(length(p)-RE)*dt; od+=d; vec2 g=sph(p,sd,RE-2.); if(g.y>0.&&g.x<g.y) continue;
  float tl=sph(p,sd,RA).y/6.; vec3 ol=vec3(0.); for(int j=0;j<6;j++) ol+=den(length(p+sd*tl*(float(j)+.5))-RE)*tl;
  vec3 a=exp(-(bR*(od.x+ol.x)+bM*1.1*(od.y+ol.y)+bO*(od.z+ol.z))); sr+=a*d.x; sm+=a*d.y; }
 float m=dot(rd,sd),g=.76; float pr=.0597*(1.+m*m),pm=.1194*(1.-g*g)*(1.+m*m)/((2.+g*g)*pow(1.+g*g-2.*g*m,1.5));
 return 22.*(sr*bR*pr+sm*bM*pm); }
void main(){ vec3 rd=normalize(vec3((uv.x-.5)*R.x/R.y*Z,uv.y*1.25+.004,1.)); vec3 c=sky(rd,S);
 float lu=dot(c,vec3(.3,.45,.25)); c=mix(c,lu*vec3(.62,.92,1.42),.34); c+=mix(vec3(.010,.017,.034),vec3(.0022,.0045,.012),smoothstep(0.,.5,rd.y))*.55; o=vec4(c,1.); }`;

// 4. Nuages en volume.
const F_CLOUD = HEAD + `
in vec2 uv; out vec4 o; uniform sampler3D V; uniform sampler2D K,H; uniform vec3 S,SC; uniform float COV,WIND,DARK,MIX,FR,OV,NB,DR,HEAD; float CV;
float n3(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return texture(V,(i+f+.5)/64.).r; }
const float LO=15.,HI=30.;
float dens(vec3 p,int oct){ float hs=(p.y-LO)/(HI-LO); if(hs<0.||hs>1.) return 0.; vec3 q=p*vec3(.075,.10,.075)+vec3(DR,T*.004,-DR*.3);
 float f=0.,a=.5,s=0.; for(int i=0;i<oct;i++){ f+=a*n3(q); s+=a; q=q*2.07+vec3(1.7,9.2,3.1); a*=.5; } f/=s; if(oct>4){ float e=n3(q*1.9+5.)*.6+n3(q*4.1)*.4; f-=(1.-smoothstep(.45,.80,f))*e*.13; }
 float big=n3(p*.021+vec3(DR*.28,3.,0.)); float pr=smoothstep(0.,.10,hs)*smoothstep(1.,.25,hs);
 float thr=mix(.74,.06,smoothstep(.0,1.,CV)*.35+CV*.65)+(.5-big)*.26*(1.-CV*.6); return clamp((f-thr-(1.-pr)*.22)*7.5,0.,1.); }
void main(){ CV=COV; if(HEAD>0.) CV*=1.-.75*(1.-smoothstep(.48,.64,COV))*smoothstep(.88-HEAD,1.06-HEAD,uv.y); vec3 rd=ray(uv); vec4 prev=texture(H,uv); if(rd.y<.018){ o=vec4(0.,0.,0.,1.); return; }
 float a=LO/rd.y,b=min(HI/rd.y,a+120.); float n=34.,dt=(b-a)/n; float j=fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584)))+FR*.61803);
 float t=a+dt*j,tr=1.; vec3 c=vec3(0.); float m=dot(rd,S); float ph=mix(.55*(1.-.09)/pow(1.09-.6*m,1.5),.09*(1.-.64)/pow(1.64-1.6*m,1.5)*2.2,.5);
 vec3 amb=texture(K,vec2(.5,.80)).rgb*1.5+texture(K,vec2(uv.x,.12)).rgb*.45; amb+=vec3(.014,.019,.032)*NB;
 for(int i=0;i<34;i++){ vec3 p=rd*t; float d=dens(p,5); if(d>.003){ float l=0.; vec3 q=p; for(int k=0;k<4;k++){ q+=S*(.7+float(k)*.7); l+=dens(q,3)*(.7+float(k)*.7); }
   float be=exp(-l*1.05)*.75+exp(-l*.24)*.25,pw=1.-exp(-d*3.5); float hs=clamp((p.y-LO)/(HI-LO),0.,1.);
   vec3 e=SC*be*ph*mix(1.,pw,.45)*1.12+mix(amb,vec3(.86,.95,1.08)*dot(amb,vec3(.34)),OV)*(.30+.62*hs)*mix(1.,.42,DARK)*mix(1.,.28+1.5*smoothstep(.30,.70,n3(p*vec3(.13,.3,.13)+vec3(DR*1.3,1.,2.))*.45+n3(p*.31+7.)*.33+n3(p*.78+3.)*.22),OV); float at=exp(-d*dt*.62); c+=tr*(1.-at)*e; tr*=at; if(tr<.015){ tr=0.; break; } } t+=dt; }
 float far=exp(-pow(a/190.,2.)); vec3 hz=texture(K,kv(uv)).rgb; hz=mix(hz,vec3(.86,.94,1.06)*dot(hz,vec3(.3,.45,.25))*.7,OV); c=mix(hz*(1.-tr),c,far);
 o=mix(prev,vec4(c,tr),MIX); }`;

// 5. Ciel, relief et sapins éclairés.
const F_SCENE = HEAD + `
in vec2 uv; out vec4 o; uniform sampler2D K,CL; uniform vec3 S,SC,MO; uniform float NIGHT,FLASH,GREY,FOG;
void main(){ vec3 rd=ray(uv); vec3 k=texture(K,kv(uv)).rgb,hz=texture(K,vec2(uv.x,.05)).rgb; float lum=dot(k,vec3(.3,.5,.2));
 k=mix(k,vec3(.86,.95,1.06)*lum*.7,GREY); hz=mix(hz,vec3(.88,.95,1.04)*dot(hz,vec3(.3,.5,.2))*.72,GREY); vec4 cl=texture(CL,uv); vec3 c=k;
 if(NIGHT>.01){ vec2 q=rd.xy/rd.z*230.; vec4 r=h4(q+300.); vec2 f=fract(q)-.5-(r.xy-.5)*.6; float st=smoothstep(.965,1.,r.z)*exp(-dot(f,f)*46.)*(.7+.3*sin(T*(2.+r.x*4.)+r.y*40.)); c+=st*NIGHT*mix(vec3(.65,.8,1.),vec3(1.,.9,.75),r.w)*.40;
  float md=acos(clamp(dot(rd,MO),-1.,1.)); float disc=smoothstep(.0225,.0212,md); vec2 mp=(rd.xy-MO.xy)/.0215; float sf=.72+.28*smoothstep(.35,.6,fbm(mp*1.7+20.)); float limb=sqrt(max(0.,1.-dot(mp,mp)));
  c+=disc*vec3(1.,.96,.88)*.62*sf*(.55+.45*limb)*NIGHT; c+=vec3(.35,.45,.7)*NIGHT*(.018*exp(-md*14.)+.04*exp(-md*60.)); }
 float sd=acos(clamp(dot(rd,S),-1.,1.)); c+=SC*(smoothstep(.0135,.0110,sd)*22.+.40*exp(-sd*40.)+.05*exp(-sd*8.))*(1.-GREY);
 c=c*cl.a+cl.rgb; c+=FLASH*vec3(.7,.8,1.)*(.12+(1.-cl.a)*.5)*exp(-length((uv-vec2(.68,.55))*vec2(1.,1.6))*2.6);
 c=mix(c,hz*.95,FOG*.96*exp(-max(rd.y,0.)*.4)); o=vec4(max(c,0.),1.); }`;

// 7. Pluie, neige, gouttes sur la vitre, rendu photo.
const F_FINAL = HEAD + `
in vec2 uv; out vec4 o; uniform sampler2D A; uniform float RAIN,SNOWF,WIND,EXP,GLASS,HEAD,FADE;
float stat(vec2 u,float t,float am){ u*=26.; vec2 id=floor(u); vec4 n=h4(id+vec2(43.,7.)); vec2 f=fract(u)-.5-(n.xy-.5)*.6; float life=fract(t*.035+n.z); float r=.10+.22*n.w; return smoothstep(r,0.,length(f*vec2(1.,.86)))*smoothstep(0.,.05,life)*smoothstep(1.,.6,life)*step(n.x*.5+n.w*.5,am); }
float slide(vec2 u,float t,float am){ vec2 a=vec2(8.,1.9); vec2 q=u; q.y+=t*.055; q*=a; float cx=floor(q.x); q.y+=h4(vec2(cx,3.)).x*9.; vec2 id=floor(q); vec4 n=h4(id+vec2(11.,57.)); if(n.w>am) return 0.; vec2 f=fract(q); f.x-=.5;
 float ti=fract(t*.10+n.z),y=ti<.82?mix(.86,.60,ti/.82)-.10*abs(sin(ti*21.))*ti:mix(.60,.86,(ti-.82)/.18); y=mix(y,.12+.7*(1.-ti),.6); float x=(n.x-.5)*.55+sin(u.y*19.+n.y*6.)*.05; vec2 d=(f-vec2(x,y))*vec2(1.,a.x/a.y); float dr=smoothstep(.20,.03,length(d*vec2(1.,.8)));
 float tr=smoothstep(y,y+.02,f.y)*smoothstep(1.,y,f.y); float w=abs(f.x-x); float dd=fract(u.y*23.+n.x)-.5; float sm=smoothstep(.10,0.,length(vec2(w,dd*.33)))*tr; return max(dr,sm*.7); }
float glass(vec2 u,float t){ return max(stat(u,t,RAIN*.55),max(slide(u,t,RAIN*.8),slide(u*1.6+4.3,t*1.1,RAIN*.55))); }
void main(){ vec2 u=vec2(uv.x*R.x/R.y,uv.y); vec2 of=vec2(0.); float dm=0.; vec2 sc=uv;
 if(RAIN*GLASS>.01){ float e=.0016,c=glass(u,T),cx=glass(u+vec2(e,0.),T),cy=glass(u+vec2(0.,e),T); of=vec2(cx-c,cy-c)*GLASS; dm=c; sc=uv-of*.40; }
 float bl=RAIN*GLASS*.9*(1.-smoothstep(.02,.2,dm)); vec3 c=textureLod(A,clamp(sc,.002,.998),bl).rgb; vec3 b1=textureLod(A,uv,4.).rgb,b2=textureLod(A,uv,6.).rgb; c+=b1*.018+b2*.028;
 vec3 lit=textureLod(A,vec2(.5,.62),7.).rgb;
 if(RAIN>.01){ float s=0.; for(int i=0;i<4;i++){ float l=1.+float(i)*.75; vec2 q=u; q.x+=q.y*WIND*.0105*(1.+.2*sin(T*.9+float(i)*1.7)); q*=vec2(34.,1.5)*l; float cx=floor(q.x); vec4 h=h4(vec2(cx,float(i)*17.+5.)); q.y+=T*(4.6+h.x*1.6)*(1.+.1*l)+h.y*10.; vec4 g=h4(vec2(cx,floor(q.y))+float(i)*31.); vec2 f=vec2(fract(q.x)-.5-(g.x-.5)*.7,fract(q.y)); float len=.22+.25*g.y; s+=step(g.z,.78*RAIN)*smoothstep(.075,0.,abs(f.x))*smoothstep(0.,len*.6,f.y)*smoothstep(len,len*.75,f.y)*(.55/l+.12); } c=mix(c,lit*2.5+.02,clamp(s*.62,0.,.82)); }
 if(SNOWF>.01){ float s=0.; for(int i=0;i<7;i++){ float l=1.+float(i)*.62,z=4.6*l; vec2 q=u; q.x+=WIND*.0035*T/ l*3.+sin(T*.6+q.y*3.+float(i)*2.)*.02; q.y+=T*(.15/ pow(l,.55)); q=q*z+float(i)*7.3; vec4 g=h4(floor(q)+float(i)*13.); vec2 f=fract(q)-.5-(g.xy-.5)*.72; float r=(.030+.045*g.w)*mix(1.7,1.,min(1.,float(i)*.45)); s+=step(g.z,.85*SNOWF)*smoothstep(r,r*mix(.05,.5,min(1.,float(i)*.3)),length(f))*mix(.42,.8,min(1.,float(i)*.35)); } c=mix(c,lit*1.9+.012,clamp(s,0.,.9)); }
 c*=EXP; c*=1.-.22*pow(length((uv-.5)*vec2(.9,1.05)),2.4)*1.2; c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14); c=pow(clamp(c,0.,1.),vec3(1./2.2)); c=mix(c,c*c*(3.-2.*c),.62); c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.10);
 if(HEAD>0.){ float L=dot(c,vec3(.3,.59,.11)),tp=1.-uv.y; float so=min(1.,(.42+max(L-.42,0.)*.25)/max(L,.001)); c*=mix(so,1.,pow(clamp((tp-HEAD)/max(FADE,.001),0.,1.),1.35)); }
 float gr=texelFetch(N,ivec2(gl_FragCoord.xy+vec2(T*911.,T*577.))&255,0).b-.5; c+=gr*.016; o=vec4(c,1.); }`;

window.PulseCiel = class {
  /// zoom et base : cadrage vertical ; haut : hauteur maximale du soleil ; vitre : gouttes.
  constructor(cv, o = {}) {
    this.cv = cv; this.o = { zoom: 1, base: .06, haut: 29, vitre: .5, nuages: .5, tete: 0, fondu: 0, soleil: [7.1, 17.67], ...o }; const g = this.g = cv.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' });
    if (!g || !g.getExtension('EXT_color_buffer_float')) throw new Error('WebGL2 indisponible');
    this.w = cv.width; this.h = cv.height; this.p = {}; this.err = [];
    const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
    let seed = 7; const rnd = () => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed / 4294967296; };
    for (let i = 0; i < 50; i++) rnd();
    const n = new Uint8Array(256 * 256 * 4).map(() => rnd() * 256); this.N = this.tex(256, 256, g.RGBA8, g.RGBA, g.UNSIGNED_BYTE, n, g.NEAREST, g.REPEAT);
    const v = new Uint8Array(64 * 64 * 64).map(() => rnd() * 256); this.V = g.createTexture(); g.bindTexture(g.TEXTURE_3D, this.V); g.pixelStorei(g.UNPACK_ALIGNMENT, 1);
    g.texImage3D(g.TEXTURE_3D, 0, g.R8, 64, 64, 64, 0, g.RED, g.UNSIGNED_BYTE, v); for (const k of [g.TEXTURE_WRAP_S, g.TEXTURE_WRAP_T, g.TEXTURE_WRAP_R]) g.texParameteri(g.TEXTURE_3D, k, g.REPEAT); g.texParameteri(g.TEXTURE_3D, g.TEXTURE_MIN_FILTER, g.LINEAR); g.texParameteri(g.TEXTURE_3D, g.TEXTURE_MAG_FILTER, g.LINEAR);
    for (const [k, f] of Object.entries({ sky: F_SKY, cloud: F_CLOUD, scene: F_SCENE, final: F_FINAL })) this.p[k] = this.prog(k, f);
    const { w, h } = this, H = (a, b, near, mip) => this.target(a, b, near, mip);
    const q = this.o.nuages; this.K = H(100, 140); this.C = [H(w * q | 0, h * q | 0), H(w * q | 0, h * q | 0)]; this.A = H(w, h, false, true);
    this.fr = 0; this.t0 = performance.now(); this.cur = null; this.goal = null; this.flash = 0; this.next = 3;
  }
  fin() { const x = this.g.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); }
  tex(w, h, i, f, t, d, filt, wrap, mip) { const g = this.g, x = g.createTexture(); g.bindTexture(g.TEXTURE_2D, x); if (mip) g.texStorage2D(g.TEXTURE_2D, 8, i, w, h); else g.texImage2D(g.TEXTURE_2D, 0, i, w, h, 0, f, t, d); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, mip ? g.LINEAR_MIPMAP_LINEAR : filt); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MAG_FILTER, filt); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_WRAP_S, wrap); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_WRAP_T, wrap); return x; }
  target(w, h, near, mip, n = 1) { const g = this.g, fb = g.createFramebuffer(), t = []; for (let i = 0; i < n; i++) t.push(this.tex(w, h, g.RGBA16F, g.RGBA, g.HALF_FLOAT, null, near ? g.NEAREST : g.LINEAR, g.CLAMP_TO_EDGE, mip)); g.bindFramebuffer(g.FRAMEBUFFER, fb); t.forEach((x, i) => g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0 + i, g.TEXTURE_2D, x, 0)); g.drawBuffers(t.map((_, i) => g.COLOR_ATTACHMENT0 + i)); g.clearColor(0, 0, 0, 1); g.clear(g.COLOR_BUFFER_BIT); return { fb, t, w, h, mip }; }
  prog(name, f) { const g = this.g, P = g.createProgram(); for (const [ty, s] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, f]]) { const sh = g.createShader(ty); g.shaderSource(sh, s); g.compileShader(sh); if (!g.getShaderParameter(sh, g.COMPILE_STATUS)) this.err.push(name + ': ' + g.getShaderInfoLog(sh)); g.attachShader(P, sh); } g.bindAttribLocation(P, 0, 'p'); g.linkProgram(P); if (this.err.length) throw new Error(this.err.join('\n')); return { P, u: {} }; }
  draw(name, dst, tx, un, sc) {
    const g = this.g, { P, u } = this.p[name]; g.useProgram(P); g.bindFramebuffer(g.FRAMEBUFFER, dst ? dst.fb : null); const w = dst ? dst.w : this.w, h = dst ? dst.h : this.h; g.viewport(0, 0, w, h);
    const loc = k => u[k] === undefined ? (u[k] = g.getUniformLocation(P, k)) : u[k]; let i = 0;
    for (const [k, x] of Object.entries({ N: this.N, ...tx })) { const l = loc(k); if (!l) continue; g.activeTexture(g.TEXTURE0 + i); g.bindTexture(k === 'V' ? g.TEXTURE_3D : g.TEXTURE_2D, x); g.uniform1i(l, i++); }
    for (const [k, x] of Object.entries({ T: this.T, R: [this.w, this.h], Z: this.o.zoom, HO: this.o.base, ...un })) { const l = loc(k); if (!l) continue; Array.isArray(x) ? g['uniform' + x.length + 'fv'](l, x) : g.uniform1f(l, x); }
    if (sc) { g.enable(g.SCISSOR_TEST); g.scissor(0, sc[0], w, sc[1]); } g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); g.drawArrays(g.TRIANGLES, 0, 3); g.disable(g.SCISSOR_TEST);
    if (dst && dst.mip) { g.activeTexture(g.TEXTURE0); g.bindTexture(g.TEXTURE_2D, dst.t[0]); g.generateMipmap(g.TEXTURE_2D); }
  }
  /// heure, ciel (clair, soleil, nuages, pluie, neige, orage, brouillard), vent km/h, température.
  set(o) {
    // Les mêmes réglages que l'app : couverture, pluie, brume, assombrissement, orage.
    const c = o.ciel, [cov, rain, fog, dark, storm] = { clair: [.16, 0, 0, 0, 0], soleil: [.27, 0, 0, 0, 0], eclaircies: [.48, 0, 0, 0, 0], nuages: [.70, 0, 0, 0, 0], pluie: [.96, .75, .14, .60, 0], orage: [1, 1, .10, 1, 1] }[c];
    this.goal = { cov, rain, snowf: 0, wind: o.vent, fog, snow: 0, dark, storm };
    if (!this.cur) this.cur = { ...this.goal }; if (this.ciel !== c) { if (c === 'orage') this.next = 0; this.ciel = c; } if (this.hour !== o.heure) { this.hour = o.heure; this.dirty = true; }
  }
  sun() {
    const [a, b] = this.o.soleil, h = this.hour, D = Math.PI / 180, f = (h - a) / (b - a), inside = f >= 0 && f <= 1, dist = f < 0 ? a - h : f > 1 ? h - b : 0;
    const el = (inside ? this.o.haut * Math.sin(Math.PI * f) - .3 : -Math.min(20, dist * 11) - .3) * D, W = Math.atan(this.w / this.h * this.o.zoom / 2) * .72, az = W * (-1 + 2 * Math.min(1.1, Math.max(-.1, f))), v = (e, z) => [Math.cos(e) * Math.sin(z), Math.sin(e), Math.cos(e) * Math.cos(z)];
    const nf = ((h - b + 24) % 24) / (24 - (b - a)), mo = v((5 + (this.o.haut - 9) * Math.sin(Math.PI * Math.min(1, nf))) * D, W * (-.8 + 1.5 * Math.min(1, nf))), S = v(el, az), deg = el / D;
    const m = 1 / (Math.sin(Math.max(el, 0)) + .15 * Math.pow(Math.max(deg, 0) + 3.885, -1.253)), up = Math.min(1, Math.max(0, (deg + 1.2) / 2.2)), T = [5.8, 13.5, 33.1].map((r, i) => Math.exp(-(r * .008 + .005 * 1.2 + [.65, 1.881, .085][i] * .015) * m) * up);
    const night = Math.min(1, Math.max(0, (-deg - 3) / 7)), nl = v => { const l = Math.hypot(...v); return v.map(x => x / l); };
    const day = deg > -2.5, L = day ? nl([S[0] * 1.5 + (S[0] < 0 ? -.35 : .35), Math.max(S[1], .035) + .02, S[2] * .18]) : nl([.55, .5, -.1]);
    return { S, deg, T, night, mo, L };
  }
  frame(now) {
    const g = this.g, t = (now - this.t0) / 1000, dt = Math.min(.1, t - (this.T || 0)); this.T = t; if (!this.goal) return;
    const c = this.cur; for (const k in c) c[k] += (this.goal[k] - c[k]) * (1 - Math.exp(-dt * 9)); this.dr = (this.dr || 0) + dt * (.005 + c.wind * .0014) * (1 + .25 * Math.sin(t * .37)); const bouge = Math.abs(this.goal.cov - c.cov) + Math.abs(this.goal.dark - c.dark) > .015;
    const s = this.sun(), ov = Math.min(1, Math.max(0, (c.cov - .6) / .32)), grey = Math.max(ov * .95, c.fog * .9), sv = 1 - .955 * Math.max(ov, c.fog * .9), I = 9;
    if (c.storm > .5 && t > this.next) { this.flash = 1; this.next = t + (Math.random() < .4 ? .16 : 1.6 + Math.random() * 3.2); } this.flash *= Math.exp(-dt * 9);
    const SC = s.T.map(x => x * I * sv), LC = s.T.map((x, i) => x * I * .9 * sv + [.028, .042, .075][i] * s.night * (1 - ov * .8)), cl = s.night > .5 ? s.mo : s.S, CC = s.night > .5 ? [.022, .03, .05] : s.T.map(x => x * I * (1 - .82 * ov)).map((x, i, a) => x + ((a[0] + a[1] + a[2]) / 3 * [.92, .98, 1.06][i] - x) * ov);
    if (this.dirty) { this.draw('sky', this.K, {}, { S: s.S }); }
    const K = this.K.t[0], a = this.C[this.fr & 1], b = this.C[1 - (this.fr & 1)]; this.draw('cloud', a, { V: this.V, K, H: b.t[0] }, { S: cl, SC: CC, COV: c.cov, WIND: c.wind, DARK: c.dark, MIX: this.fr < 3 ? 1 : bouge ? .6 : this.dirty ? .35 : .13, FR: this.fr % 64, OV: ov, DR: this.dr, HEAD: this.o.tete, NB: Math.min(1, Math.max(0, (3 - s.deg) / 7)) }); this.dirty = false;
    const com = { S: s.S, SC, L: s.L, LC, MO: s.mo, COV: c.cov, WIND: c.wind, FOG: c.fog, SNOW: c.snow, NIGHT: s.night * (1 - ov), FLASH: this.flash, GREY: grey, RAIN: c.rain };
    this.draw('scene', this.A, { K, CL: a.t[0] }, com);
    const ex = .27 * (1 - .42 * c.storm) * (1 + .15 * ov * (1 - s.night)) * Math.pow(2, s.deg > 12 ? 0 : s.deg > -1 ? (12 - s.deg) / 13 * 1.05 : 1.05 + Math.min(1, (-1 - s.deg) / 6.5) * 2.6);
    this.draw('final', null, { A: this.A.t[0] }, { RAIN: c.rain, SNOWF: c.snowf, WIND: c.wind, EXP: ex, GLASS: this.o.vitre, HEAD: this.o.tete, FADE: this.o.fondu }); this.fr++;
  }
};
})();
