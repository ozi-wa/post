const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const seg=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);
const eo5=x=>1-Math.pow(1-x,5);
const eob=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
function vis(id,on){$(id).style.display=on?'block':'none'}
function set(id,o,tx=0,ty=0,s=1,r=0,blur=0){const e=$(id);e.style.opacity=o;e.style.transform=`translate(${tx}px,${ty}px) scale(${s}) rotate(${r}deg)`;e.style.filter=blur>0.3?`blur(${blur}px)`:'none'}
function bg(t){t=(window.__REAL!==undefined)?window.__REAL:t;$('grid').style.transform=`translate(${-(t*30)%90}px,${-(t*45)%90}px)`;
  $('glow').style.transform=`translate(${Math.sin(t*.8)*120}px,${Math.cos(t*.6)*140}px)`;
  if($('glow2'))$('glow2').style.transform=`translate(${Math.cos(t*.7)*140}px,${Math.sin(t*.5)*120}px)`;}
function flash(t,at,len=.25,peak=.85){const p=t<at?0:Math.max(0,1-(t-at)/len);$('flash').style.opacity=p*peak}
const WA_SVG='<svg width="78" height="78" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.6 11.6 0 0 0 4.4 3.9c1.6.7 2.3.8 3.1.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.6-.3z"/></svg>';
const CK_SVG='<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"><path d="M4 12l5 5L20 6"/></svg>';
const BG_HTML='<div class="layer" id="bg"><div class="grid" id="grid"></div><div class="glow" id="glow"></div><div class="glow2" id="glow2"></div><div class="vig"></div></div>';

function installHolds(H){const d=window.render;window.render=function(tr){let off=0,ta=null;for(const[a,du] of H){const rs=a+off;if(tr>=rs+du){off+=du}else if(tr>rs){ta=a;break}}if(ta===null)ta=tr-off;window.__REAL=tr;d(ta)}}
