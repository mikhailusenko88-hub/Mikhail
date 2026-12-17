# Картинки для Яндекс Ритма: карусели 1080x1440 (общий вид + крупный план), обложка 1920x1080, аватар
import sys,os
from PIL import Image
S=sys.argv[1]; INT=S+'/mb/0f7s1eez/img/int/'; O=S+'/ritm/'; os.makedirs(O,exist_ok=True)
I=lambda sc,p: Image.open(f'{INT}{sc}/{p}.jpg').convert('RGB')
def pair(name,a,b):
    im=Image.new('RGB',(1080,1440),(38,41,46))
    im.paste(I(*a).resize((1080,720),Image.LANCZOS),(0,0)); im.paste(I(*b).resize((1080,720),Image.LANCZOS),(0,720))
    im.save(O+name+'.jpg',quality=92,subsampling=0)
P=[('r2-1',('bed1','3-7'),('bedd','3-7')),('r2-2',('bed1','a910'),('bedd','a910')),('r2-3',('bed1','3-12'),('bedd','3-12')),
   ('r4-1',('hall','3-15'),('halld','3-15')),('r4-2',('hall','a907'),('halld','a907')),('r4-3',('hall','3-9'),('halld','3-9')),
   ('r6-1',('tv1','3-15'),('tv','3-15')),('r6-2',('tv1','3-9'),('tv','3-9'))]
for p in P: pair(*p)
for n,p in (('r7-1','2-9'),('r7-2','3-9'),('r7-3','5-9')): pair(n,('cl',p),('tvd',p))
c=Image.new('RGB',(1920,1080))
for i,(sc,p,fx) in enumerate((('bedd','3-7',.62),('tvd','a910',.75),('halld','3-12',.45))):
    im=I(sc,p); s=1080/im.height; im=im.resize((round(im.width*s),1080),Image.LANCZOS); x=int((im.width-640)*fx); c.paste(im.crop((x,0,x+640,1080)),(i*640,0))
c.save(O+'oblozhka-1920x1080.jpg',quality=93,subsampling=0)
Image.open(S+'/brand/brand/files/png/icon-square-anthracite-1024.png').convert('RGB').save(O+'avatar-1024.png')
fs=sorted(f for f in os.listdir(O) if f.startswith('r')); sh=Image.new('RGB',(270*6,360*2+540),'white')
for i,f in enumerate(fs): sh.paste(Image.open(O+f).resize((270,360)),(270*(i%6),360*(i//6)))
sh.paste(c.resize((960,540)),(0,720)); sh.paste(Image.open(O+'avatar-1024.png').resize((300,300)),(1000,740)); sh.save(S+'/rsheet.jpg',quality=85)
