/* Cada cena define DUR e em(t): o instante t (segundos) dá sempre a mesma imagem. */
const q=s=>document.querySelector(s),qa=s=>[...document.querySelectorAll(s)];
const lim=x=>Math.min(1,Math.max(0,x)),su=x=>{x=lim(x);return x*x*(3-2*x)},pr=(t,a,d=.45)=>su((t-a)/d);
const mola=x=>{x=lim(x);return 1-Math.pow(1-x,3)*Math.cos(x*4)};
/* entra em a, sai em b (se houver); dy = deslocamento de entrada */
function ver(e,t,a,b,dy=40,d=.45){const i=a<=0?1:pr(t,a,d),o=b==null?0:pr(t,b-.3,.3);e.style.opacity=i*(1-o);e.style.transform='translateY('+(dy*(1-i)-dy*.6*o)+'px)'}
/* legendas: [segundo, etiqueta, título] */
function legendas(top,L){L.forEach(([t,k,x])=>{const e=document.createElement('div');e.className='leg';e.style.top=top+'px';e.innerHTML=(k?'<div class="k">'+k+'</div>':'')+'<div class="t">'+x+'</div>';document.body.append(e)});
  const E=qa('.leg');return t=>L.forEach((l,i)=>ver(E[i],t,l[0],L[i+1]?.[0]))}
function toque(t,a,x,y){const d=q('.dedo'),k=t-a;if(k<-.5||k>.4)return 0;d.style.left=x+'px';d.style.top=y+'px';d.style.opacity=k<0?su((k+.5)/.25):1-su(k/.4);
  d.style.transform='scale('+(k<-.1?1.1:k<0?1.1-.4*su((k+.1)/.1):.7+.6*su(k/.4))+')';return 1}
