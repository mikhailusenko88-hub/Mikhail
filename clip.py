# Вертикальные клипы 1080x1920 из готовых 3D-кадров img/int: общий вид сверху, крупный план снизу, панели меняются «рейка за рейкой»
import sys, math, subprocess, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
S=sys.argv[1]; INT=S+'/mb/0f7s1eez/img/int/'; OUT=S+'/clips/'
FPS=30; W,H=1080,1920; IW,IH=1080,720
F='/usr/share/fonts/opentype/inter/'
f=lambda n,s: ImageFont.truetype(F+n,s)
BG=(38,41,46); WHITE=(255,255,255); GREY=(195,202,210)
T1,T2=262,1112      # верх двух кадров
def hexrgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def load(sc,p,col=None):
    im=Image.open(f'{INT}{sc}/{p}.jpg').convert('RGB')
    if col:
        a=np.asarray(im,float); m=np.asarray(Image.open(f'{INT}{sc}/mask.png').convert('LA'),float)[...,1:]/255
        a=a*(1-m)+a*(hexrgb(col)/np.array([239,238,234]))*m
        im=Image.fromarray(np.clip(a,0,255).astype('uint8'))
    return im
def zoom(im,z,cx=.5,cy=.5):
    w,h=im.size; cw,ch=w/z,h/z; x=(w-cw)*cx; y=(h-ch)*cy
    return np.asarray(im.resize((IW,IH),Image.LANCZOS,box=(x,y,x+cw,y+ch)),float)
def slats(a,b,t,n=18,soft=.28):
    """t 0..1: полосы слева направо, каждая проявляется со своей задержкой"""
    x=np.arange(IW); k=np.floor(x/IW*n)/n
    p=np.clip((t*(1+soft)-k*1.0)/soft,0,1); p=p*p*(3-2*p)
    return a*(1-p[None,:,None])+b*p[None,:,None]
def ctext(d,y,s,ft,fill):
    d.text((W/2,y),s,font=ft,fill=fill,anchor='mm')
def make(name,title,big,det,items,question,hold=2.1,first=1.5,endt=3.2):
    n=len(items); tr=.62
    sw=[first+i*(hold) for i in range(n-1)]   # моменты начала смены
    dur=sw[-1]+hold+endt; N=int(dur*FPS)
    A=[load(big,p,c) for p,c,_ in items]; B=[load(det,p,c) for p,c,_ in items]
    ft=f('Inter-SemiBold.otf',64); fc=f('Inter-SemiBold.otf',46); fs=f('Inter-Regular.otf',40); fq=f('Inter-SemiBold.otf',54)
    logo=Image.open(S+'/brand/brand/files/png/logo-short-for-dark-transparent-2400.png').convert('RGBA'); lw=250; logo=logo.resize((lw,int(lw*logo.height/logo.width)),Image.LANCZOS)
    base=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(base)
    L=title.split('\n'); y0=150 if len(L)==2 else 180
    for i,l in enumerate(L): ctext(d,y0+i*70-(0 if len(L)==1 else 12),l,ft if i==0 else f('Inter-Regular.otf',44),WHITE if i==0 else GREY)
    ctext(d,1878,'3D-визуализация',fs,GREY)
    base=np.asarray(base,float)
    caps=[]
    for i,(p,c,nm) in enumerate(items):
        im=Image.new('RGB',(W,130),BG); dd=ImageDraw.Draw(im)
        dd.text((48,65),str(i+1),font=fc,fill=(126,151,173),anchor='lm'); dd.text((104,65),nm,font=fc,fill=WHITE,anchor='lm')
        for j in range(n):
            cx=W-48-(n-1-j)*34; r=9
            dd.ellipse((cx-r,65-r,cx+r,65+r),fill=WHITE if j==i else (85,92,102))
        caps.append(np.asarray(im,float))
    # финал: крупный план = n вертикальных полос с номерами
    endz=dur-endt; fin=np.zeros((IH,IW,3)); sw_w=IW/n
    for i in range(n):
        x0,x1=int(i*sw_w),int((i+1)*sw_w); w=x1-x0
        src=np.asarray(load('cl',items[i][0],items[i][1]).resize((IW,IH),Image.LANCZOS),float); o=IW//3
        fin[:,x0:x1]=src[:,o:o+w]; 
        if i: fin[:,x0-3:x0+3]=np.array(BG)
    fi=Image.fromarray(fin.astype('uint8')); dd=ImageDraw.Draw(fi)
    for i in range(n):
        cx=(i+.5)*sw_w; dd.ellipse((cx-44,56,cx+44,144),fill=BG,outline=WHITE,width=3); dd.text((cx,100),str(i+1),font=fq,fill=WHITE,anchor='mm')
    fin=np.asarray(fi,float)
    qi=Image.new('RGB',(W,130),BG); dd=ImageDraw.Draw(qi); dd.text((W/2,65),question,font=fq,fill=WHITE,anchor='mm'); qi=np.asarray(qi,float)
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',OUT+name+'.wav','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',OUT+name+'.mp4']
    sound(OUT+name+'.wav',dur,sw,tr,endz)
    P=subprocess.Popen(cmd,stdin=subprocess.PIPE); still={}
    for k in range(N):
        t=k/FPS; i=sum(t>=s for s in sw); z=1+.05*t/dur; fr=base.copy()
        ia=max(0,i-1) if i and t<sw[i-1]+tr else i
        a1=zoom(A[ia],z,.45,.6); b1=zoom(B[ia],1.0+.09*t/dur,.6,.4); cap=caps[i]
        if ia!=i:
            q=(t-sw[i-1])/tr; a1=slats(a1,zoom(A[i],z,.45,.6),q); b1=slats(b1,zoom(B[i],1.0+.09*t/dur,.6,.4),q)
        if t>=endz:
            q=min(1,(t-endz)/.5); b1=slats(b1,fin,q,n=n,soft=.6); cap=caps[i]*(1-q)+qi*q
        fr[T1:T1+IH]=a1; fr[T1+IH:T1+IH+130]=cap; fr[T2:T2+IH]=b1
        fr=np.clip(fr,0,255).astype('uint8')
        if k in (int(.6*FPS),int((sw[0]+tr*.5)*FPS),int((sw[-1]+1.2)*FPS),N-10): Image.fromarray(fr).save(f'{OUT}{name}_{k:04d}.jpg',quality=88)
        P.stdin.write(fr.tobytes())
    P.stdin.close(); P.wait(); print(name,round(dur,1),'с')
def sound(path,dur,sw,tr,endz,sr=48000):
    rng=np.random.default_rng(7); n=int((dur+.1)*sr); y=np.zeros(n); tt=np.arange(n)/sr
    def add(t0,s,g=1):
        i=int(t0*sr); e=min(n,i+len(s)); 
        if i<n: y[i:e]+=s[:e-i]*g
    def tok(f0,dec=.035,g=1):
        t=np.arange(int(.16*sr))/sr; s=np.sin(2*np.pi*f0*t)*np.exp(-t/dec)+.45*np.sin(2*np.pi*f0*2.76*t)*np.exp(-t/(dec*.45))
        nz=rng.normal(size=len(t))*np.exp(-t/.004)*.25; return (s+nz)*g
    def bar(f0,dec=.55):
        t=np.arange(int(1.6*sr))/sr; a=np.minimum(1,t/.004); return a*(np.sin(2*np.pi*f0*t)*np.exp(-t/dec)+.22*np.sin(2*np.pi*f0*4*t)*np.exp(-t/(dec*.25)))
    notes=[261.63,293.66,329.63,392.0,440.0,523.25]
    # мягкая подложка: два аккорда
    for ch,(t0,t1) in (((130.81,196.0,329.63),(0,dur*.5)),((146.83,220.0,349.23),(dur*.5,endz)),((130.81,196.0,329.63,392.0),(endz,dur))):
        m=(tt>=t0)&(tt<t1+.4); x=tt[m]-t0; L=t1-t0+.4; env=np.clip(x/.5,0,1)*np.clip((L-x)/.5,0,1)
        for f0 in ch: y[m]+=.035*env*(np.sin(2*np.pi*f0*x)+.3*np.sin(2*np.pi*f0*2.003*x))
    add(.05,bar(notes[0]),.22)
    for i,s0 in enumerate(sw):
        for j in range(18): add(s0+tr*(j/18)*.92, tok(520+18*j+30*i), .10+.004*j)
        add(s0+tr,bar(notes[i+1]),.24)
    for j in range(len(sw)+1): add(endz+.08*j,bar(notes[j]),.17)
    y*=np.clip((dur-tt)/.35,0,1); y=np.tanh(y*1.1); y*=.71/np.abs(y).max()
    r=np.concatenate([np.zeros(int(.011*sr)),y])[:n]*.35+y*.65; st=np.stack([y,r],1)
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype('<i2').tobytes())
WOOD=[('3-7',None,'Дуб натуральный · 3-7'),('3-12',None,'Бетон серый · 3-12'),('3-15',None,'Светлое дерево · 3-15'),('3-9',None,'Орех тёмный · 3-9'),('a910',None,'Белая «волна» · A910')]
COL=[('a910','#F6F4EF','Белый'),('a910','#A4AE98','Шалфей'),('a910','#B4694B','Терракота'),('a910','#2F3F57','Глубокий синий'),('a910','#45474A','Графит')]
if __name__=='__main__':
    import os; os.makedirs(OUT,exist_ok=True); which=sys.argv[2:]
    if 'k1' in which: make('k1-tv','Стена за телевизором\n5 вариантов одной полосы','tv1','tvd',WOOD,'Какую бы выбрали вы?')
    if 'k2' in which: make('k2-spalnya','Рейки вместо изголовья\nодна спальня, 5 панелей','bed1','bedd',WOOD,'Какую бы выбрали вы?')
    if 'k3' in which: make('k3-prihozhaya','Рейки в прихожей\n5 панелей на одной стене','hall','halld',WOOD,'Какую бы выбрали вы?')
    if 'k4' in which: make('k4-pokraska','Одна панель, 5 цветов\nA910 «волна» под покраску','sofa1','sofad',COL,'Какой цвет ваш?')
