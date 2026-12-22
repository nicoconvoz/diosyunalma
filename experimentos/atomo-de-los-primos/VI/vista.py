import numpy as np,json
t,a,b,c,d=np.loadtxt("ondas.csv",delimiter=',',skiprows=1).T
e=a*a+b*b;f=c*c+d*d
i=e.argmax();j=f.argmax()
assert i==93659 and j==99767
def grupo(x,k):
    return np.round(x[k-1600:k+1600].reshape(400,8).max(axis=1),10).tolist()
html="""<!DOCTYPE html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Átomo VI · Vuelo del murciélago</title>
<style>
*{box-sizing:border-box}body{background:#071320;color:#ecf5fb;font:16px system-ui;margin:0}main{max-width:950px;margin:auto;padding:4vw 5vw}header{display:flex;justify-content:space-between;color:#76ded1;letter-spacing:.11em;font:bold 12px monospace}h1{font:normal clamp(28px,5vw,49px) Georgia;margin:.6em 0 .25em}p{color:#abc5d8;line-height:1.45}canvas{width:100%;display:block}section{display:flex;gap:16px;align-items:center}button{border:none;border-radius:30px;background:#83ebd6;padding:10px 22px;font-weight:bold;color:#071320;cursor:pointer}input{accent-color:#83ebd6;width:100%}small{display:block;color:#a7bfd4;line-height:1.55;margin-top:16px}#etapa{min-height:3em;color:#ffdb90}footer{border-top:1px solid #345064;margin-top:24px;padding-top:12px;color:#96b8ca;font-size:12px}
</style>
<main><header><span>DIOSYUNALMA / ÁTOMO VI</span><span>427 PIEZAS</span></header><h1>El vuelo del murciélago</h1>
<p>Un pulso entra, se dispersa y vuelve a concentrarse con ayuda de una memoria ideal.</p>
<canvas id="c" width="1440" height="720" aria-label="Comparación entre los picos del primer paso y el reenvío con conjugación de fase"></canvas>
<p id="etapa" aria-live="polite"></p><section><button id="btn">Pausa</button><input type="range" min="0" max="1200" value="0" aria-label="Avance de la animación" id="slider"></section>
<small>Las dos curvas usan la misma escala de energía, de 0 a 100 %. Cada barra muestra el máximo de ocho muestras en una ventana centrada en el pico. El vuelo guía la lectura y el tiempo está comprimido. La entrada inicial y el reenvío usan la misma unidad de energía. No se incluyó el consumo del equipo de grabación.</small>
<footer>Idea de Nico Astorga · Simulación de Yui (ChatGPT) · Datos de vuelo.cpp · 32 pasos por unidad</footer></main>
<script>
const datos=DATOS,ctx=document.getElementById("c").getContext("2d"),btn=document.getElementById("btn"),slider=document.getElementById("slider"),etapa=document.getElementById("etapa");
ctx.scale(2,2);
let t=0,go=true,prev=performance.now();
function texto(s,x,y,color,size,bold=false){ctx.fillStyle=color;ctx.font=(bold?'bold ':'')+size+'px system-ui';ctx.fillText(s,x,y)}
function bat(x,y,flap){
ctx.save();ctx.translate(x,y);
for(const sign of [-1,1]){ctx.save();ctx.scale(sign,1);ctx.fillStyle='#8bd3ff';ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(15,-18*flap,37,-24*flap);ctx.quadraticCurveTo(28,-13*flap,27,5-8*flap);ctx.quadraticCurveTo(18,-6*flap,15,8-3*flap);ctx.quadraticCurveTo(7,2,0,12);ctx.fill();ctx.fillStyle='#ceb3ff';ctx.beginPath();ctx.moveTo(0,3);ctx.lineTo(7,-11);ctx.lineTo(6,3);ctx.fill();ctx.restore()}
ctx.fillStyle='#b4ceff';ctx.beginPath();ctx.ellipse(0,3,6,10,0,0,7);ctx.fill();ctx.fillStyle='#101c3a';ctx.fillRect(-4,-1,2,2);ctx.fillRect(2,-1,2,2);ctx.restore()}
function render(){
ctx.clearRect(0,0,720,360);const gold='#ffcc76',mint='#78e6cf',grey='#a5c2d5';
let phase=t<460?0:t<650?1:t<1080?2:3;
const desc=['1 / Escucha. Las piezas dispersan el pulso. La memoria guarda lo que llega a la costura.','2 / Reenvío. La última muestra sale primero y cada fase cambia de signo.','3 / Reencuentro. Las contribuciones llegan alineadas a la misma muestra.','4 / Balance. El pico reúne el 99,9998 % de la energía inicial. No hubo ganancia neta.'][phase];
if(etapa.textContent!==desc)etapa.textContent=desc;
for(let h=0;h<2;h++){
let base=168+184*h,ratio=Math.max(0,Math.min(1,(t-(h?650:0))/(h?430:460))),color=h?mint:gold;
texto(h?'SEGUNDO PASO · CON ESPEJO':'PRIMER PASO · SIN ESPEJO',14,base-141,color,15,true);
texto(ratio>=.505?(h?'99,9998 %':'7,10 %'):'…',563,base-140,color,23,true);
for(let v of [0,50,100]){ctx.fillStyle='#243b50';ctx.fillRect(62,base-v*1.14,606,1);texto(v+' %',6,base-v*1.14+4,grey,12)}
ctx.fillStyle=color;for(let i=0;i<Math.floor(400*ratio);i++){let val=datos[h][i]*114;ctx.fillRect(62+1.51*i,base-val,1.8,val)}
if((phase==0&&h==0)||(phase==2&&h==1))bat(62+604*ratio,base-70+12*Math.cos(t/40),Math.sin(t/11));
}
if(phase==1)bat(665-(t-460)*603/190,184+30*Math.sin((t-460)/60),Math.sin(t/11));
slider.value=t;
}
function loop(now){if(go){t=Math.min(1200,t+Math.min(80,now-prev)/10);render();if(t>=1200){go=false;btn.textContent='Repetir'}}prev=now;requestAnimationFrame(loop)}
btn.onclick=()=>{if(t>=1200)t=0;go=!go;btn.textContent=go?'Pausa':'Seguir'};
slider.oninput=()=>{go=false;t=+slider.value;btn.textContent=t>=1200?'Repetir':'Seguir';render()};
if(matchMedia('(prefers-reduced-motion: reduce)').matches){go=false;t=1200;btn.textContent='Repetir'}render();requestAnimationFrame(loop);
</script></html>"""
open('Vuelo.html','w').write(html.replace('DATOS',json.dumps([grupo(e,i),grupo(f,j)])))
