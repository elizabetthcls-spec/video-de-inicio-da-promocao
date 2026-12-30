# monta o trecho da promoção (Ótica Mabe) no padrão visual do v2
import numpy as np, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
A,B,FPS=0.85,29.85,30; N=round((B-A)*FPS); W,H=1080,1920; ADI=0.05
AM,PT,BR=(255,180,0),(0,0,0),(255,255,255)
RAW='trabalho/src.rgb'
# (inicio, fim, [palavras com tempo]) legendas
L=[("VOCÊS 1.32 ACHARAM 1.52 MESMO 1.92",2.08),("QUE 2.08 A 2.24 MABE 2.32 NÃO 2.64 IA 2.80",3.04),("FAZER 3.04 NADA 3.20 ESPECIAL 3.44",3.76),("NESSE 3.76 FINAL 4.00 DE 4.24 ANO? 4.32",4.56),
("VOCÊ 4.56 TÁ 4.80 MUITO 4.96 ENGANADA, 5.12",5.6),("MEU 5.60 AMOR. 5.76",6.08),("E 6.08 OUTRA 6.32 COISA 6.48 QUE 6.64 EU 6.72 SEI 6.80",7.04),("É 7.04 QUE 7.12 VOCÊ 7.20 JÁ 7.36 FEZ 7.52",7.76),
("MAS 10.80 AGORA 11.12 ISSO 11.36 VAI 11.60 MUDAR. 11.76",12.0),("E 12.00 SABE 12.16 POR 12.48 QUÊ? 12.56",12.96),("PORQUE 12.96 VOCÊ 13.20 VAI 13.36 FAZER 13.52 O 13.68 SEU 13.76",13.92),
("VOCÊ 23.04 VAI 23.20 COMEÇAR 23.36 O 23.68 2027 23.84",24.72),("ENXERGANDO 24.72 TUDO 25.36",25.68),("E 25.68 COM 25.84 MUITO 26.00 ESTILO, 26.16",26.64),("MEU 26.64 AMOR. 26.80",27.04),
("E 27.04 É 27.20 CLARO 27.28 QUE 27.52 EU 27.60 JÁ 27.68",27.84),("PEGUEI 27.84 O 28.08 MEU 28.16",28.4),("E 28.40 EU 28.56 VOU 28.64 MOSTRAR 28.80",29.12),("PRA 29.12 VOCÊS. 29.36",B+1)]
# faixas: texto, tamanho, fundo, letra, entrada
F=[(7.76,10.80,[("UM MILHÃO DE ORÇAMENTOS",66,PT,AM,7.76),("E NUNCA FEZ",62,BR,PT,8.88),("TEU ÓCULOS DE GRAU",62,BR,PT,9.52)]),
(13.92,20.80,[("PRÉ-CADASTRO NA MABE",74,PT,AM,13.92),("ELES VÃO TE ENVIAR UM VOUCHER",54,BR,PT,15.44),("VOCÊ VAI ATÉ A LOJA",54,BR,PT,16.88),("VAI FAZER O SEU ÓCULOS DE GRAU",54,BR,PT,18.96)]),
(20.80,23.40,[("VOCÊ VAI GANHAR",62,BR,PT,20.80),("UM ÓCULOS DE SOL",88,PT,AM,21.36),("DE BRINDE",112,AM,PT,22.40)])]
# aproximações nas trocas de frase: (tempo, zoom, zoom no fim do trecho)
Z=[(0,1.0,1.0),(6.08,1.08,1.10),(10.80,1.0,1.0),(12.96,1.05,1.08),(20.80,1.14,1.16),(23.04,1.0,1.02),(27.04,1.07,1.07)]
def fonte(z):
    f=ImageFont.truetype('fontes/Spartan.ttf',z); f.set_variation_by_axes([800]); return f
BB=ImageFont.truetype('fontes/Bebas.ttf',78)
def larg(f,s,tr): return f.getlength(s)+tr*(len(s)-1)
def escreve(d,x,y,s,f,tr,**k):
    for i,c in enumerate(s): d.text((x+f.getlength(s[:i+1])-f.getlength(c)+i*tr,y),c,font=f,anchor='ls',**k)
def faixa(s,z,bg,fg):
    f=fonte(z); tr=-.02*z; w=round(larg(f,s,tr)+2*(.46*z+3)); h=round(z*1.67); m=40; cap=-f.getbbox('H',anchor='ls')[1]
    im=Image.new('RGBA',(w+2*m,h+2*m)); sh=Image.new('L',im.size); ImageDraw.Draw(sh).rounded_rectangle((m,m+8,m+w,m+h+8),9,fill=95)
    im.putalpha(sh.filter(ImageFilter.GaussianBlur(13))); t=Image.new('RGBA',im.size); d=ImageDraw.Draw(t); d.rounded_rectangle((m,m,m+w-1,m+h-1),9,fill=bg+(255,))
    escreve(d,m+(w-larg(f,s,tr))/2,m+h/2+cap/2,s,f,tr,fill=fg+(255,)); im.alpha_composite(t); return im,w,h,m
FX=[]
for a,b,ls in F:
    y=1120; o=[]
    for s,z,bg,fg,t in ls:
        im,w,h,m=faixa(s,z,bg,fg); assert w<=W-2*50,(s,w); o.append((im,(W-w)//2-m,y-m,t)); y+=h+15
    assert y<1670,y; FX.append((a,b,o))
def legenda(ws,k):
    s=' '.join(w for w,_ in ws); tr=1.6; tw=larg(BB,s,tr); assert tw<900,(s,tw); im=Image.new('RGBA',(round(tw)+60,130)); sh=Image.new('RGBA',im.size)
    for lay,off in((sh,4),(im,0)):
        d=ImageDraw.Draw(lay); n=0
        for i,(w,_) in enumerate(ws):
            x=30+BB.getlength(s[:n])+n*tr; escreve(d,x,95+off,w,BB,tr,fill=(0,0,0,150) if off else ((AM if i==k else BR)+(255,)),stroke_width=3 if not off else 4,stroke_fill=(0,0,0,150 if off else 255)); n+=len(w)+1
        if off: sh=lay.filter(ImageFilter.GaussianBlur(5))
    sh.alpha_composite(im)
    # letra por cima do contorno vizinho
    d=ImageDraw.Draw(sh); n=0
    for i,(w,_) in enumerate(ws): escreve(d,30+BB.getlength(s[:n])+n*tr,95,w,BB,tr,fill=(AM if i==k else BR)+(255,)); n+=len(w)+1
    return sh,(W-sh.width)//2,1354-95
LG=[]
for s,b in L:
    p=s.split(); ws=[(p[i],float(p[i+1])) for i in range(0,len(p),2)]; LG.append((ws[0][1],b,ws,[legenda(ws,k) for k in range(len(ws))]))
ease=lambda u:1-(1-min(max(u,0),1))**3
def zoom(t):
    i=max(j for j in range(len(Z)) if t>=Z[j][0]-1e-6); a,z0,z1=Z[i]; b=Z[i+1][0] if i+1<len(Z) else B; z=z0+(z1-z0)*(t-a)/(b-a)
    if i:
        u=ease((t-a)/.2); z=Z[i-1][2]*(1-u)+z*u
    return z
def quadro(n,src):
    t=A+n/FPS; z=zoom(t); w,h=720/z,1280/z; x,y=(720-w)*.5,(1280-h)*.25
    im=Image.fromarray(src).resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)).filter(ImageFilter.UnsharpMask(1.6,45,2)).convert('RGBA'); q=t+ADI
    for a,b,o in FX:
        if a<=q<b:
            for g,x,y,e in o:
                if q>=e:
                    u=ease((q-e+1/FPS)/.2); y+=round(26*(1-u))
                    if u<1: g=g.copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*u)))
                    im.alpha_composite(g,(x,y))
            return im.convert('RGB')
    for a,b,ws,ims in LG:
        if a<=q<b: g,x,y=ims[max(i for i,(_,e) in enumerate(ws) if q>=e)]; im.alpha_composite(g,(x,y)); break
    return im.convert('RGB')
def bloco(c):
    i,a,b=c; m=np.memmap(RAW,np.uint8,'r').reshape(-1,1280,720,3)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','ultrafast','-crf','8','-threads','1',f'trabalho/b{i}.mkv'],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(quadro(n,m[n]).tobytes())
    p.stdin.close(); assert p.wait()==0; return b-a
if __name__=='__main__':
    m=np.memmap(RAW,np.uint8,'r').reshape(-1,1280,720,3); assert len(m)>=N,(len(m),N)
    if sys.argv[1]=='fotos':
        ts=[float(x) for x in sys.argv[2:]]; o=Image.new('RGB',(len(ts)*364,640))
        for i,t in enumerate(ts): n=round((t-A)*FPS); o.paste(quadro(n,m[n]).resize((360,640),Image.LANCZOS),(i*364,0))
        o.save('trabalho/fotos.png'); quadro(round((ts[0]-A)*FPS),m[round((ts[0]-A)*FPS)]).save('trabalho/um.png')
    else:
        k=[round(N*i/8) for i in range(9)]
        with Pool(4) as p: print(sum(p.imap(bloco,[(i,k[i],k[i+1]) for i in range(8)])),'quadros')
