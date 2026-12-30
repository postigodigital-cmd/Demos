/* Barra de estado do telemóvel (hora, câmara, rede, Wi-Fi e bateria): a mesma em todas as peças.
   Funciona no browser (<script src>) e em Node (require). Medidas em DESIGN.md, "Telemóvel em todas as peças".
   Uso: ecra.insertAdjacentHTML('afterbegin', MOLDURA.barra('#1E3227'))  -> ocupa a largura do ecrã, com altura = largura x 50/390. */
(function(g){
const rgb=c=>{let m=/^#(\w{6})$/.exec(c);if(m)return[0,2,4].map(i=>parseInt(m[1].substr(i,2),16));m=/rgba?\(([^)]+)/.exec(c);return m?m[1].split(',').map(Number):[255,255,255]};
const escura=c=>{const[r,v,a]=rgb(c);return .299*r+.587*v+.114*a<140};
const barra=(fundo='#ffffff',tinta)=>{const c=tinta||(escura(fundo)?'#ffffff':'#141414');
  return `<svg class="barra-tel" viewBox="0 0 390 50" aria-hidden="true" style="display:block;width:100%;height:auto;background:${fundo}">`
  +`<text x="58" y="33" text-anchor="middle" style="font:600 17px 'DM Sans',D,system-ui,sans-serif" fill="${c}">9:41</text><rect x="139" y="11" width="112" height="30" rx="15" fill="#000"/>`
  +`<g fill="${c}"><rect x="293" y="28" width="3.2" height="4.5" rx="1"/><rect x="298" y="25.5" width="3.2" height="7" rx="1"/><rect x="303" y="23" width="3.2" height="9.5" rx="1"/><rect x="308" y="20" width="3.2" height="12.5" rx="1"/>`
  +`<g transform="translate(316.5 20.3) scale(1.06)"><path d="M8 11.5 5.6 9a3.4 3.4 0 0 1 4.8 0zM3.2 6.6a6.8 6.8 0 0 1 9.6 0l-1.6 1.6a4.5 4.5 0 0 0-6.4 0zM.8 4.2a10.2 10.2 0 0 1 14.4 0l-1.6 1.6a7.9 7.9 0 0 0-11.2 0z"/></g>`
  +`<rect x="339" y="20.5" width="23" height="12" rx="3.6" fill="none" stroke="${c}" stroke-opacity=".55"/><rect x="341" y="22.5" width="19" height="8" rx="2"/><rect x="363.4" y="24.5" width="1.8" height="4" rx=".9" opacity=".6"/></g></svg>`};
/* cor da página encostada ao topo do ecrã (cabeçalho ou faixa); se for fotografia, a cor do corpo */
const corTopo=(d,x=190)=>{const w=d.defaultView;let e=d.elementFromPoint(x,2);
  for(;e;e=e.parentElement){const s=w.getComputedStyle(e),c=rgb(s.backgroundColor);if(c.length<4||c[3]>.85)return s.backgroundColor;if(e.tagName=='BODY')break}
  return w.getComputedStyle(d.documentElement).backgroundColor.replace(/^rgba\(0, 0, 0, 0\)$/,'#ffffff')};
const M={barra,corTopo,ALT:50/390};if(typeof module!='undefined'&&module.exports)module.exports=M;else g.MOLDURA=M;
})(typeof window!='undefined'?window:globalThis);
