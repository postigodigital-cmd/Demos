# Imagem do esboço (APROVADA pelo Francisco a 3/12/2026 21h: "Para os mails também. Que saiam sempre assim. Com esta qualidade!")
# Tablet ao alto + telemóvel à frente, com barra de estado (9:41, rede, wi-fi, bateria), fundo transparente, 2x de resolução, sem texto na imagem (exceto a linha do autor quando a licença da foto o exige).
# Uso: python3 _modelo/teaser2.py <slug> <pasta_saida>  -> <slug>-email.png (transparente, 1000x820, no email com width="340")
#                                                        -> <slug>-ig.jpg (1200x1200, fundo branco, para Instagram/Messenger)
import sys,os
from playwright.sync_api import sync_playwright
from PIL import Image
s=sys.argv[1]; outdir=sys.argv[2] if len(sys.argv)>2 else '.'
import json,html as H
import tempfile; tmp=tempfile.mkdtemp(); os.chdir(tmp)
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
url=f'file://{REPO}/{s}/index.html'
# linha com o autor, só quando a foto principal o exige ("credito_imagem" no JSON do esboço)
j=f'{REPO}/_modelo/{s}.json'; credito=json.load(open(j,encoding='utf-8')).get('credito_imagem') if os.path.exists(j) else None
CRED=f'<div style="position:absolute;left:95px;width:530px;bottom:2px;text-align:center;font-size:{min(18,int(1000/len(credito)))}px;line-height:20px;white-space:nowrap;color:#666">{H.escape(credito)}</div>' if credito else ''
SB='''<div class="sb"><b>9:41</b><span><svg width="18" height="12" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5" width="3" height="7" rx="1"/><rect x="10" y="2.5" width="3" height="9.5" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg><svg width="16" height="12" viewBox="0 0 16 12"><path d="M8 11.5 5.6 9a3.4 3.4 0 0 1 4.8 0zM3.2 6.6a6.8 6.8 0 0 1 9.6 0l-1.6 1.6a4.5 4.5 0 0 0-6.4 0zM.8 4.2a10.2 10.2 0 0 1 14.4 0l-1.6 1.6a7.9 7.9 0 0 0-11.2 0z"/></svg><svg width="26" height="12" viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor"/><rect x="2" y="2" width="17" height="8" rx="2"/><rect x="23.5" y="4" width="2" height="4" rx="1"/></svg></span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    # tablet screen area 540x(740-24 status)=716 css -> render page at 768 wide, height proportional
    tw,th=540,716; vw=760; vh=int(vw*th/tw)
    pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);pg.goto(url);pg.wait_for_timeout(900);pg.screenshot(path='tab.png')
    pw,phh=246,512; vw2=390; vh2=int(vw2*phh/pw)
    pg=b.new_page(viewport={'width':vw2,'height':vh2},device_scale_factor=3);pg.goto(url);pg.wait_for_timeout(900);pg.screenshot(path='tm.png')
    html=f'''<html><head><style>*{{margin:0;box-sizing:border-box}}body{{background:transparent;width:1000px;height:820px;position:relative;font-family:-apple-system,Roboto,"DM Sans",sans-serif}}
.tab{{position:absolute;left:95px;top:20px;width:576px;height:776px;background:#141414;border-radius:40px;padding:18px;box-shadow:0 24px 48px rgba(0,0,0,.22)}}
.tab .ec{{width:540px;height:740px;border-radius:18px;overflow:hidden;background:#fbf8f2}}
.ph{{position:absolute;left:635px;top:250px;width:270px;height:560px;background:#141414;border-radius:46px;padding:12px;box-shadow:0 24px 48px rgba(0,0,0,.32)}}
.ph .ec{{width:246px;height:536px;border-radius:35px;overflow:hidden;background:#fbf8f2;position:relative}}
.ph .ilha{{position:absolute;left:50%;top:7px;width:58px;height:18px;margin-left:-29px;background:#141414;border-radius:12px;z-index:2}}
.sb{{display:flex;justify-content:space-between;align-items:center;color:#111;background:#fbf8f2}}
.ph .sb{{height:24px;padding:0 13px 0 22px;font-size:12px}}.ph .sb span{{gap:3px}}.ph .sb svg{{transform:scale(.85)}}.tab .sb{{height:24px;padding:0 18px;font-size:12px}}
.sb span{{display:flex;gap:5px;align-items:center}}.sb svg{{fill:#111;color:#111}}
.ec img{{display:block;width:100%}}
</style></head><body>
<div class="tab"><div class="ec">{SB}<img src="tab.png" style="height:716px;object-fit:cover;object-position:top"></div></div>
<div class="ph"><div class="ec"><div class="ilha"></div>{SB}<img src="tm.png" style="height:512px;object-fit:cover;object-position:top"></div></div>
{CRED}</body></html>'''
    open('t.html','w').write(html)
    pg=b.new_page(viewport={'width':1000,'height':820},device_scale_factor=2);pg.goto('file://'+os.path.abspath('t.html'));pg.wait_for_timeout(800)
    pg.screenshot(path=f'{s}.png',omit_background=True);b.close()
im=Image.open(f'{s}.png')
os.makedirs(outdir,exist_ok=True)
im.save(os.path.join(outdir,f'{s}-2x.png'),optimize=True)
im.resize((1000,820),Image.LANCZOS).save(os.path.join(outdir,f'{s}-email.png'),optimize=True)
B=Image.new('RGBA',(2000,2000),(255,255,255,255));B.alpha_composite(im,(0,(2000-im.height)//2))
B.convert('RGB').resize((1200,1200),Image.LANCZOS).save(os.path.join(outdir,f'{s}-ig.jpg'),quality=90)
print('ok',os.path.join(outdir,f'{s}-email.png'),os.path.join(outdir,f'{s}-ig.jpg'))
