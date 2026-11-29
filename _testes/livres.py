# Procura fotos CC0 no WordPress Photo Directory e guarda miniaturas para escolha.
import sys, re, json, urllib.request, urllib.parse, os
H={"User-Agent":"Mozilla/5.0"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
os.makedirs("_testes/livres",exist_ok=True)
res={}
for linha in open("_testes/livres.txt",encoding="utf-8"):
    p=linha.strip().split(" ",1)
    if len(p)<2: continue
    chave,termo=p
    if os.path.exists(f"_testes/livres/{chave}.json"): continue
    urls=[]
    try:
        js=json.loads(get("https://wordpress.org/photos/wp-json/wp/v2/photos?per_page=12&search="+urllib.parse.quote(termo)))
        for it in js:
            s=json.dumps(it)
            m=re.findall(r'https://pd\.w\.org/[0-9]{4}/[0-9]{2}/[^"\\]+?\.(?:jpe?g|png|webp)',s)
            full=[u for u in m if not re.search(r'-\d+x\d+\.',u)]
            if full: urls.append(full[0])
    except Exception as e:
        print("api falhou",termo,e)
    if not urls:
        try:
            h=get("https://wordpress.org/photos/?s="+urllib.parse.quote(termo)).decode("utf-8","ignore")
            urls=list(dict.fromkeys(re.sub(r'-\d+x\d+(\.\w+)$',r'\1',u) for u in re.findall(r'https://pd\.w\.org/[0-9]{4}/[0-9]{2}/[^"\' ]+?\.(?:jpe?g|png|webp)',h)))[:12]
        except Exception as e: print("html falhou",termo,e)
    out=[]
    for i,u in enumerate(urls[:10]):
        try:
            from PIL import Image; import io
            im=Image.open(io.BytesIO(get(u))).convert("RGB"); w,h=im.size
            im.thumbnail((360,360)); f=f"_testes/livres/{chave}-{i}.jpg"; im.save(f,quality=70)
            out.append({"i":i,"url":u,"w":w,"h":h})
        except Exception as e: print("img falhou",u,e)
    json.dump({"termo":termo,"fotos":out},open(f"_testes/livres/{chave}.json","w"),indent=1)
    print(chave,len(out))
