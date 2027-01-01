"""rodar na raiz: de original.jpg grava cena.jpg e mask.png (R = folhas e flores perto, G = jardim desfocado ao fundo, B = corpo) e luz.png (R = cachorro inteiro, G = piso com sol, B = pelo)"""
import cv2,numpy as np
o=cv2.imread('cenas/03/original.jpg');H,W=o.shape[:2];k=1.024;s=lambda p:(np.array(p)*k).astype(np.int32)
a,b,c,d=(np.array([1318,470,1414,502])*k).astype(int) # placa do radio, sem letras
p=o[b:d,a:c].copy();o[b:d,a:c]=cv2.GaussianBlur(p,(0,0),6)
cv2.imwrite('cenas/03/cena.jpg',cv2.resize(o,(2560,1440),interpolation=cv2.INTER_LANCZOS4),[1,94])
def poly(ps):
    x=np.zeros((H,W),np.uint8)
    for q in ps:cv2.fillPoly(x,[s(q)],255)
    return x
g=lambda m,b:cv2.GaussianBlur(m,(0,0),b)
# silhueta do cachorro por grabcut
dog=poly([[(700,110),(790,85),(880,105),(950,190),(960,270),(1000,370),(1060,480),(1150,620),(1230,770),(1290,930),(1400,960),(1530,1040),(1400,1062),(1240,1050),(1020,1055),(880,1062),(670,1045),(740,960),(720,800),(660,600),(660,480),(720,300),(620,255),(600,170)]])
gm=np.full((H,W),cv2.GC_BGD,np.uint8);gm[cv2.dilate(dog,np.ones((45,45)))>0]=cv2.GC_PR_BGD;gm[dog>0]=cv2.GC_PR_FGD;gm[cv2.erode(dog,np.ones((61,61)))>0]=cv2.GC_FGD
cv2.grabCut(o,gm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
dg=np.where((gm==1)|(gm==3),255,0).astype(np.uint8);dg=cv2.morphologyEx(dg,cv2.MORPH_OPEN,np.ones((9,9)));dg=cv2.morphologyEx(dg,cv2.MORPH_CLOSE,np.ones((15,15)))
n,l,st,_=cv2.connectedComponentsWithStats(dg);dg=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
dg|=poly([[(600,165),(625,155),(655,175),(720,290),(660,280),(610,225)]]) # focinho
fixo=cv2.dilate(dg,np.ones((25,25)))
radio=poly([[(1165,285),(1610,285),(1610,615),(1680,615),(1680,1040),(1130,1040),(1130,600),(1165,600)]])
poste=poly([[(1715,-10),(1900,-10),(1910,980),(1710,980)]])
grade=poly([[(150,412),(2010,412),(2010,960),(150,960)]])
perto=poly([[(-60,-60),(700,-60),(700,60),(640,130),(560,225),(440,225),(330,240),(200,190),(60,250),(-60,250)],[(-60,275),(150,270),(345,390),(410,500),(410,610),(340,700),(210,720),(-60,690)],[(1760,500),(2060,480),(2060,690),(1880,700),(1790,750),(1760,640)]])
R=np.where((fixo>0)|(poste>0),0,perto).astype(np.uint8)
fundo=poly([[(-60,-60),(2060,-60),(2060,412),(-60,412)]])
G=np.where((fixo>0)|(cv2.dilate(radio,np.ones((15,15)))>0)|(cv2.dilate(poste,np.ones((15,15)))>0)|(perto>0),0,fundo).astype(np.uint8)
corpo=poly([[(700,330),(930,300),(1040,480),(1160,660),(1230,800),(1180,900),(980,960),(760,900),(690,640),(670,480)]])
B=np.where(dg>0,corpo,corpo//2).astype(np.uint8)
cv2.imwrite('cenas/03/mask.png',cv2.merge([g(B,30),np.minimum(g(G,12),255),g(R,9)]))
piso=poly([[(-60,960),(2060,960),(2060,1200),(-60,1200)]]);piso[(fixo>0)]=0
cv2.imwrite('cenas/03/luz.png',cv2.merge([g(dg,5),g(piso,10),g(dg,2)]))
v=o.copy();v[dg>0]=(v[dg>0]*.5+np.array([0,0,127])).astype(np.uint8);m=cv2.imread('cenas/03/mask.png');cv2.imwrite('/tmp/v.jpg',cv2.resize(np.hstack([v,m]),None,fx=.45,fy=.45))
# versao em pe: copa das arvores acima da foto (espelho sem o cachorro, cada vez mais desfocado)
c=cv2.imread('cenas/03/cena.jpg').astype(np.float32);h,w=c.shape[:2];f=int(h*.46);t=c[:f].copy()
x0,x1=int(w*.285),int(w*.495);sx=int(w*.475);esp=c[:f,sx:sx+(x1-x0)][:,::-1]
al=np.zeros((f,w),np.float32);cv2.ellipse(al,(int(w*.39),int(h*.34)),(int(w*.088),int(h*.29)),0,0,360,1,-1);al=cv2.GaussianBlur(al,(0,0),22)[:,x0:x1,None]
t[:,x0:x1]=t[:,x0:x1]*(1-al)+esp*al
t[int(h*.235):]=t[int(h*.235):int(h*.235)+1]*0+t[2*int(h*.235)-np.arange(int(h*.235),f)-1]
b1,b2=cv2.GaussianBlur(t,(0,0),16),cv2.GaussianBlur(t,(0,0),44)
y=np.arange(f)[:,None,None]/h;a=np.clip(y/.06,0,1);b=np.clip((y-.05)/.14,0,1);t=(t*(1-a)+b1*a)*(1-b)+b2*b
cv2.imwrite('cenas/03/topo.jpg',t.clip(0,255).astype(np.uint8),[1,92])
