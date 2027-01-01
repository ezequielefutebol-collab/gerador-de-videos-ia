const C=document.getElementById('c'),g=C.getContext('2d'),PI=Math.PI,INK='#120d1c';
const cl=x=>Math.max(0,Math.min(1,x)),sg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,t)=>a+(b-a)*t,
es=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-(1-cl(x))**3,rn=i=>{let x=Math.sin(i*127.1+3)*43758.5;return x-Math.floor(x)};
function rr(x,y,w,h,r,f,s,l=6){g.beginPath();g.roundRect(x,y,Math.max(0,w),Math.max(0,h),r);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=l;g.stroke()}}
function el(x,y,a,b,f,s,l=6){g.beginPath();g.ellipse(x,y,Math.max(0,a),Math.max(0,b),0,0,7);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=l;g.stroke()}}
function po(p,f,s,l=6){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath();if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=l;g.lineJoin='round';g.stroke()}}
function ln(p,s,l){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.strokeStyle=s;g.lineWidth=l;g.lineCap=g.lineJoin='round';g.stroke()}
function limb(p,c,w){ln(p,INK,w+12);ln(p,c,w)}
function gl(x,y,r,c,a){let q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(0,0,0,0)');g.save();g.globalAlpha=a;g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function vg(y0,y1,a,b){let q=g.createLinearGradient(0,y0,0,y1);q.addColorStop(0,a);q.addColorStop(1,b);return q}
function tx(s,x,y,z,c,f='Montserrat',w=900){g.font=`${w} ${z}px ${f}`;g.textAlign='center';g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y)}
function cam(x,y,z,f,r=0){g.save();g.translate(540,960);g.rotate(r);g.scale(z,z);g.translate(-x,-y);f();g.restore()}
const LEO={skin:'#e9a878',hair:'#2b1a2e',st:0,top:'#e0a526'};
const PP=[{skin:'#f1c39c',hair:'#8d8a99',st:1,top:'#5b7f8c',gls:1},{skin:'#8a5236',hair:'#1c1220',st:2,top:'#a8443c'},{skin:'#e2a27a',hair:'#7a3b1f',st:3,top:'#4c7a55'},{skin:'#c98456',hair:'#231727',st:4,top:'#6b5596',beard:1},{skin:'#f3cfae',hair:'#c98a35',st:3,top:'#9c4a6b',gls:1},{skin:'#a4683f',hair:'#d8d4dc',st:1,top:'#46618f',beard:1},{skin:'#eab38a',hair:'#3a2030',st:0,top:'#3e7d7a'},{skin:'#70422c',hair:'#160e18',st:4,top:'#b5762f'}];
// face: center, scale; lx,ly gaze -1..1; fear 0..1
function face(x,y,s,o,lx=0,ly=0,fear=0,blink=0){g.save();g.translate(x,y);g.scale(s,s);const h=o.hair;
 if(o.st==3){rr(-116,-100,232,250,90,h,INK)}
 if(o.st==2){el(0,-70,128,105,h,INK)}
 el(-100,12,20,26,o.skin,INK);el(100,12,20,26,o.skin,INK);
 rr(-98,-108,196,226,92,o.skin,INK,7);
 g.save();g.beginPath();g.roundRect(-95,-105,190,220,90);g.clip();g.fillStyle='rgba(60,10,60,.16)';g.fillRect(38,-120,90,260);
 if(o.beard){g.fillStyle=h;g.beginPath();g.ellipse(0,112,104,72,0,0,7);g.fill()}g.restore();
 if(o.st==0){g.beginPath();g.moveTo(-104,-20);g.quadraticCurveTo(-125,-140,-20,-142);g.quadraticCurveTo(20,-172,58,-138);g.quadraticCurveTo(122,-120,102,-18);g.quadraticCurveTo(84,-62,56,-72);g.quadraticCurveTo(10,-48,-34,-76);g.quadraticCurveTo(-84,-62,-104,-20);g.fillStyle=h;g.fill();g.strokeStyle=INK;g.lineWidth=7;g.lineJoin='round';g.stroke()}
 if(o.st==1){el(-96,-34,26,44,h,INK);el(96,-34,26,44,h,INK)}
 if(o.st==4){g.beginPath();g.moveTo(-98,-44);g.quadraticCurveTo(-100,-128,0,-128);g.quadraticCurveTo(100,-128,98,-44);g.quadraticCurveTo(0,-84,-98,-44);g.fillStyle=h;g.fill();g.strokeStyle=INK;g.lineWidth=7;g.stroke()}
 if(o.st==3||o.st==2){g.beginPath();g.moveTo(-96,-30);g.quadraticCurveTo(-90,-122,0,-120);g.quadraticCurveTo(90,-122,96,-30);g.quadraticCurveTo(40,-50,10,-86);g.quadraticCurveTo(-30,-46,-96,-30);g.fillStyle=h;g.fill()}
 const ex=42,er=L(24,33,fear);for(const k of[-1,1]){el(k*ex,2,er,er*1.12*(1-blink)+2,blink>.8?INK:'#fff',INK,5);
  if(blink<.6)el(k*ex+lx*(er-11),2+ly*(er-9),L(12,8,fear),L(13,8,fear)*(1-blink),INK);
  ln([[k*ex-24,-40-fear*16+k*fear*-0+ (k<0?fear*8:-fear*8)*-1*k*k],[k*ex+22,-40-fear*16+(k<0?-fear*10:fear*10)]],h=='#d8d4dc'||h=='#8d8a99'?'#6d6878':h,10)}
 if(o.gls){for(const k of[-1,1])rr(k*ex-34,-30,68,62,24,'rgba(190,220,240,.18)',INK,6);ln([[-8,-4],[8,-4]],INK,6)}
 ln([[lx*6,20],[lx*6+9,38],[lx*6-3,42]],'rgba(80,20,30,.55)',6);
 if(fear>.4)el(lx*4,76,17+fear*5,12+fear*16,'#3b0f1e',INK,5);else ln([[-20+lx*5,72],[lx*5,76],[20+lx*5,72]],INK,7);
 if(fear>.6){g.fillStyle='#9fd8ee';for(const k of[-1,1]){g.beginPath();g.ellipse(k*82,-50+k*14,7,12,0,0,7);g.fill()}}
 g.restore()}
function badge(x,y,s,r=0){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);rr(-46,-26,92,52,8,'#fff6e2',INK,5);tx('LÉO',0,3,34,INK);g.restore()}
// person feet at origin ~640 tall
function man(x,y,s,o,q={}){g.save();g.translate(x,y);g.scale((q.flip?-1:1)*s,s);const w=q.walk,ph=(q.ph||0),a=w?Math.sin(ph)*46:16,b=w?Math.abs(Math.cos(ph))*10:Math.sin(ph)*4,up=q.fear||0;
 el(0,4,120,18,'rgba(0,0,0,.4)');
 limb([[-26,-200-b],[-26-a*.5+(w?0:-6),-100],[-26-a,-14]],'#2f3a63',50);limb([[26,-200-b],[26+a*.6,-100],[26+a,-14]],'#3a4675',50);
 rr(-26-a-34,-30,76,32,14,'#f0e9dc',INK);rr(26+a-34,-30,76,32,14,'#f0e9dc',INK);
 limb([[-74,-352-b],[-104-up*14,L(-270,-300,up)-b],[L(-88+a*.6,-66,up),L(-196,-388,up)-b]],o.top,42);
 rr(-88,-396-b,176,220,56,o.top,INK,7);g.fillStyle='rgba(60,10,60,.16)';g.fillRect(40,-380-b,42,190);
 ln([[-18,-388-b],[-18,-340-b]],'#fff3d2',6);ln([[18,-388-b],[18,-346-b]],'#fff3d2',6);
 if(o==LEO&&!q.nob){g.save();if(q.flip){g.scale(-1,1);badge(0,-292-b,.8,-.04)}else badge(0,-292-b,.8,.04);g.restore()}
 limb([[74,-352-b],[104+up*14,L(-270,-300,up)-b],[L(88-a*.6,66,up),L(-196,-388,up)-b]],o.top,42);
 if(up>.5){el(-66,-392-b,22,22,o.skin,INK);el(66,-392-b,22,22,o.skin,INK)}else{el(-88+a*.6,-184-b,22,22,o.skin,INK);el(88-a*.6,-184-b,22,22,o.skin,INK)}
 face(0,-498-b,1,o,q.lx||0,q.ly||0,q.fear||0,q.bl||0);g.restore()}
function back(x,y,s){g.save();g.translate(x,y);g.scale(s,s);rr(-150,-250,300,420,100,LEO.top,INK,9);rr(-96,-290,192,90,44,'#c48c18',INK,8);el(-104,-388,20,26,LEO.skin,INK);el(104,-388,20,26,LEO.skin,INK);rr(-106,-520,212,236,100,LEO.hair,INK,8);g.restore()}

// letreiro: W=[[palavra,inicio,fim]...]; HOT = palavras em amarelo
function mkcaps(W){let R=[],c=[];for(const w of W){c.push(w);let s=c.map(x=>x[0]).join(' ');if(/[.?!]"?$/.test(w[0])||/[:,]$/.test(w[0])&&s.length>6||s.length>=20){R.push(c);c=[]}}if(c.length)R.push(c);return R}
function caps(G,HOT,t,y0=1440){let i=G.findIndex((c,k)=>t>=c[0][1]-.05&&t<Math.min(c[c.length-1][2]+.25,(G[k+1]||[[0,99]])[0][1]-.05));if(i<0)return;let z=76;g.font=`900 ${z}px Montserrat`;let rows=[[]],w=0;
 for(const q of G[i]){let s=q[0].replace(/"/g,'').toUpperCase(),k=g.measureText(s).width;if(w&&w+k>860){rows.push([]);w=0}rows[rows.length-1].push([s,q[1],k,HOT.includes(q[0].replace(/[".,:?!]/g,'').toLowerCase())]);w+=k+22}
 rows.forEach((r,ri)=>{let tw=r.reduce((s,q)=>s+q[2]+22,-22),x=540-tw/2,y=y0+ri*92;for(const q of r){let u=eo(sg(t,q[1]-.05,q[1]+.1));if(u>0){g.save();g.translate(x+q[2]/2,y);let e=L(.7,1,u);g.scale(e,e);g.globalAlpha=u;g.font=`900 ${z}px Montserrat`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.strokeStyle='#0a0612';g.lineWidth=22;g.strokeText(q[0],0,0);g.fillStyle=q[3]?'#ffce3a':'#fff';g.fillText(q[0],0,0);g.restore()}x+=q[2]+22}})}
function play(SC,t,G,HOT){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,1080,1920);let k=0;SC.forEach((s,i)=>{if(t>=s[0]-1e-6)k=i});SC[k][1](t-SC[k][0],t);
 let q=g.createRadialGradient(540,900,500,540,960,1250);q.addColorStop(0,'rgba(5,0,15,0)');q.addColorStop(1,'rgba(5,0,15,.72)');g.fillStyle=q;g.fillRect(0,0,1080,1920);caps(G,HOT,t)}
