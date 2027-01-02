#!/usr/bin/env python3
"""Som das cenas, sintetizado aqui (sem direitos de terceiros). python3 som.py <cena> <segundos> <saida.wav>"""
import sys,wave
import numpy as np
SR=48000;cena,dur,saida=sys.argv[1],float(sys.argv[2]),sys.argv[3]
N=int(dur*SR);mus=np.zeros(N,np.float32);efe=np.zeros(N,np.float32);rng=np.random.default_rng(4)
def por(b,t,x,v=1.):
    i=int(t*SR);x=x[:max(0,N-i)];b[i:i+len(x)]+=(x*v).astype(np.float32)
tt=lambda d:np.arange(int(d*SR))/SR
hz=lambda n:440*2**((n-69)/12)
def marimba(n,d=1.3):
    t=tt(d);f=hz(n);return (np.sin(2*np.pi*f*t)*np.exp(-t*4.2)+.22*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*16)+.12*np.sin(2*np.pi*f*2*t)*np.exp(-t*7))*np.minimum(1,t/.004)
def fundo(ns,d):
    t=tt(d);e=np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9);return sum(np.sin(2*np.pi*hz(n)*t+k)+.4*np.sin(2*np.pi*hz(n)*1.003*t) for k,n in enumerate(ns))*e/len(ns)
def ruido(d,lo,hi):
    n=int(d*SR);F=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/SR);F[(f<lo)|(f>hi)]=0;x=np.fft.irfft(F,n);return x/np.abs(x).max()
def toque(t):x=tt(.09);por(efe,t,np.sin(2*np.pi*(900-3500*x)*x)*np.exp(-x*55),.5)
def aviso(t,v=.32,a=79,b=84):por(efe,t,marimba(a,.9),v);por(efe,t+.12,marimba(b,1.1),v)
def lapis(t,d):x=ruido(d,1800,6500);u=np.linspace(0,1,len(x));por(efe,t,x*np.sin(np.pi*u)**.5*(.65+.35*np.sin(2*np.pi*9*d*u)),.075)
def sopro(t,d=.6):x=ruido(d,300,2200);u=np.linspace(0,1,len(x));por(efe,t,x*np.sin(np.pi*u)**2,.12)
def musica(a,b,acordes,passo,v=.2,vf=.09):
    comp=passo*8;t=a;k=0
    while t<b-.2:
        ac=acordes[k%len(acordes)];d=min(comp+.9,b-t+.9);por(mus,t,fundo([n-12 for n in ac],d),vf)
        for j,i in enumerate([0,2,1,3,2,1,3,2]):
            if t+j*passo<b:por(mus,t+j*passo,marimba((ac+[ac[0]+12])[i]),v*(1 if j%4==0 else .7))
        t+=comp;k+=1
D,Bm,G,A,Em=[62,66,69],[59,62,66],[55,59,62],[57,61,64],[52,55,59]
up=lambda c:[n+12 for n in c]
if cena=='candeeiro':
    musica(0,6.3,[Bm,G],.42,.11,.1);musica(6.3,10.2,[A],.42,.13,.09);musica(10.4,dur-.6,[up(D),up(G)],.3,.2,.1)
    for t in (.4,.8,1.2,10.2,10.38):por(efe,t,ruido(.12,100,900)*np.exp(-tt(.12)*20),.13)
    sopro(2.8);aviso(4.6,.2,74,74);toque(5.6);aviso(6.8);por(efe,8.3,marimba(76),.25);aviso(10.6,.3,81,86)
elif cena=='23h47':
    musica(0,7.4,[Bm,Em],.5,.08,.12);sopro(7.6,1.1);musica(8.7,12.7,[G,A],.36,.15,.1);musica(12.9,dur-.8,[up(D),up(G),up(A),up(D)],.3,.2,.1)
    for t in (.7,3.4,5.3):aviso(t,.3,76,72)
    for i in range(3):toque(9.6+i*.22)
    toque(11.4);sopro(12.5,1.4);aviso(13.9,.32,81,86);toque(15.8);por(efe,16,marimba(86),.25)
elif cena=='encomendas':
    musica(0,6.3,[Bm,G],.42,.11,.1);musica(6.7,10.2,[G,A],.36,.15,.09);musica(10.4,dur-.7,[up(D),up(G)],.3,.2,.1)
    por(efe,.9,ruido(.1,100,900)*np.exp(-tt(.1)*22),.16);sopro(2.8)
    for t in (3.8,4.3,5.6):toque(t)
    aviso(5.8);sopro(6.3,1)
    for i in range(3):por(efe,7.5+i*.5,marimba([74,78,81][i]),.2);por(efe,10.95+i*.35,ruido(.14,200,2600)*np.exp(-tt(.14)*24),.16);por(efe,10.95+i*.35,marimba([81,86,90][i]),.2)
    sopro(10.1,1)
elif cena=='guia':
    musica(0,5.9,[G,Em],.4,.1,.1);musica(6.2,10,[G,A],.36,.15,.09);musica(10.3,dur-.7,[up(D),up(G)],.3,.2,.1)
    for t in (1,2.6,3.5,4.4):aviso(t,.24,76,72)
    sopro(6.2,.8);toque(8.6);aviso(8.7,.24)
    for i in range(4):por(efe,10.5+i*.5,marimba([78,81,86,90][i]),.24)
elif cena=='documentos':
    musica(0,5.6,[Bm,Em],.3,.1,.1);musica(6,9.6,[G,A],.36,.14,.09);musica(9.8,11.8,[A],.36,.13,.09);musica(11.9,dur-.7,[up(D),up(G)],.3,.2,.1)
    for a,b in ((.5,1.3),(1.9,2.5),(2.6,3.2),(3.7,4.2),(4.3,4.9),(11.9,13.1)):
        for t in np.arange(a,b,.13):por(efe,t,ruido(.05,150,1100)*np.exp(-tt(.05)*70),.12)
    for t in (1.3,3.2):por(efe,t,marimba(64),.24);por(efe,t+.14,marimba(59),.24)
    aviso(4.9,.2,74,74);sopro(6);toque(7);toque(7.6);toque(8.7);aviso(8.9);aviso(10.1);aviso(13.1,.3,81,86)
elif cena=='marcacoes':
    musica(0,5.5,[Bm,G],.4,.08,.09);musica(5.8,10.2,[G,A],.36,.15,.09);musica(10.4,dur-.8,[up(D),up(G),up(A)],.3,.2,.1)
    x=ruido(dur,250,1400);por(efe,0,x*(.8+.2*np.sin(2*np.pi*.41*tt(dur)[:len(x)])),.035)
    for t in (0,1.7,3.4):
        for j in range(6):por(efe,t+.05+j*.16,marimba(88 if j%2 else 84,.3),.17)
    toque(7.6);toque(8.9);aviso(9)
    for t in (11.4,12.1,12.8):aviso(t,.24,81,86)
elif cena=='orcamento':
    lapis(.05,.7);lapis(.8,.6);lapis(1.5,.5);musica(1.8,6,[Bm,G],.42,.1,.1);musica(6.2,12,[G,A],.36,.15,.09);musica(12.2,dur-.8,[up(D),up(G),up(A)],.3,.2,.1)
    for i in range(4):por(efe,3+i*.45,marimba(64+i%2*2),.2);aviso(6.9+i*1.3,.24,[74,76,78,81][i],[78,81,83,86][i])
    aviso(12.6);toque(14.5)
elif cena=='checkin':
    x=ruido(dur,900,7000);por(efe,0,x*np.interp(tt(dur)[:len(x)],[0,9.6,11,dur],[1,1,.35,.25]),.05)
    musica(0,4.2,[Bm],.5,.08,.12);musica(4.6,9.3,[G,A],.36,.14,.09);musica(9.9,dur-.7,[up(D),up(G)],.3,.2,.1)
    lapis(.7,1.4);lapis(2.1,1.4)
    for i in range(3):por(efe,5.5+i*.7,marimba([74,78,81][i]),.22)
    toque(8);aviso(8.1);sopro(9.8,.9)
    for i in range(8):por(efe,10.8+i*.18,ruido(.05,150,900)*np.exp(-tt(.05)*60),.1)
elif cena=='inscricoes':
    musica(0,2.2,[G],.42,.12,.09);sopro(1.9,1.8);sopro(2.3,1.2);musica(4.6,8.2,[G,A],.36,.15,.09);musica(8.4,dur-.8,[up(D),up(G),up(A),up(D)],.3,.18,.1)
    por(efe,2.15,ruido(.1,300,3000)*np.exp(-tt(.1)*40),.2);toque(7.2);aviso(7.3)
    for i in range(1,24):por(efe,8.7+3.4*i/23,marimba([74,78,81,86][i%4],.5),.12)
    aviso(12.7,.28,81,86)
elif cena=='menu':
    musica(0,2.9,[up(G)],.3,.17,.09);musica(5,8.4,[G,A],.36,.14,.09);musica(8.6,dur-.7,[up(D),up(G)],.3,.2,.1)
    for i in range(8):por(efe,.55+i*.31,ruido(.12,1200,5200)*np.exp(-tt(.12)*30),.13)
    por(efe,3.1,marimba(64),.28);por(efe,3.3,marimba(59),.28);toque(6.8);aviso(6.9,.22,74,71)
    for i in range(3):lapis(9.7+i*.3,.35);por(efe,10+i*.3,marimba([78,81,86][i]),.2)
elif cena=='caso':
    musica(0,5.6,[D,G],.4,.13,.1);musica(5.7,11.4,[Bm,G,A],.38,.14,.09);musica(11.6,dur-.8,[up(D),up(G),up(A)],.32,.18,.1)
    for t in (2.8,5.6,8.3,11.5,14):sopro(t,.6)
    toque(10.35);toque(10.65);aviso(11,.24)
elif cena=='palco': # vídeos de gerar.js: 4.º argumento = início,fim,toques
    ini,fi,*tq=map(float,sys.argv[4].split(','))
    musica(0,ini,[G],.42,.1,.1);sopro(ini-.4);musica(ini,fi,[D,G,Bm,A],.38,.13,.09);sopro(fi-.2);musica(fi+.2,dur-.5,[up(D),up(G)],.3,.2,.1)
    for t in tq:toque(t)
    aviso(max(tq)+.25,.24)
elif cena=='cartoes': # vídeos só de texto: 4.º argumento = entrada de cada cartão
    tq=list(map(float,sys.argv[4].split(',')))
    musica(0,tq[1],[G],.42,.1,.1);musica(tq[1],tq[-1],[D,G,Bm,A],.38,.13,.09);musica(tq[-1]+.1,dur-.5,[up(D),up(G)],.3,.2,.1)
    for t in tq[1:]:sopro(max(0,t-.3));por(efe,t+.15,marimba(78),.2)
    aviso(tq[-1]+.35,.24,81,86)
else:
    musica(3.8,dur-.8,[up(D),up(Bm),up(G),up(A)],.3,.19,.09)
    for a,d in ((.25,.35),(.6,.5),(.9,.8),(1.7,.6),(2.35,.4),(2.75,.45),(3.2,.35)):lapis(max(0,a-.8),d)
    for t0,n in ((4,9),(4.6,12),(5.5,6),(5.9,8)):
        for i in range(n):por(efe,t0+i*.085,ruido(.02,1500,5000)*np.exp(-tt(.02)*160),.1)
    for i in range(4):por(efe,7.55+i*.12,marimba([74,78,81,86][i]),.22)
    sopro(8.3,.8);sopro(10.6,1);toque(14.5);aviso(14.75,.3,81,86)
# pequena sala e fecho suave
x=mus+efe
for d,g in ((.043,.16),(.071,.12),(.113,.08)):k=int(d*SR);x[k:]+=g*x[:-k].copy()
x*=np.minimum(1,(dur-np.arange(N)/SR)/.9);x=np.tanh(x*1.6);x*=.7/np.abs(x).max()
with wave.open(saida,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
