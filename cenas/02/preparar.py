"""rodar na raiz: tira os fogos parados de original.jpg e grava cena.jpg, fogos.jpg e mask.png"""
import cv2,numpy as np
o=cv2.imread('cenas/02/original.jpg').astype(np.float32);H,W=o.shape[:2]
F=[(987,113,92,250),(1300,145,112,305),(1542,206,82,325)]
m=np.zeros((H,W),np.uint8)
for x,y,r,b in F:
    cv2.circle(m,(x,y),r,255,-1);cv2.rectangle(m,(x-16,y),(x+16,b),255,-1)
m[:, 1068:1186]=0   # montante da janela
k=(m>0).astype(np.float32);v=1-k
def nb(sx,sy):
    a=cv2.GaussianBlur(o*v[...,None],(0,0),sigmaX=sx,sigmaY=sy);b=cv2.GaussianBlur(v,(0,0),sigmaX=sx,sigmaY=sy);return a/(b[...,None]+1e-4),b
# preenche por colunas (dobras da cortina) e, onde faltar, com raio maior
f1,b1=nb(5,75);f2,b2=nb(40,90);w=np.clip(b1/.12,0,1)[...,None];low=f1*w+f2*(1-w)
# textura do tecido: da faixa vizinha
tx=o-cv2.GaussianBlur(o,(0,0),6);rg=np.random.default_rng(3);z=rg.normal(size=(H,W)).astype(np.float32)
ty=cv2.GaussianBlur(z,(0,0),sigmaX=.8,sigmaY=5)*2.2+cv2.GaussianBlur(z[::-1],(0,0),sigmaX=4,sigmaY=.8)*1.6+cv2.GaussianBlur(z[:,::-1],(0,0),.9)*1.5
ty=(ty*(4.2/ty.std()))[...,None]*np.array([.9,1,1.05],np.float32)/.55
sm=cv2.GaussianBlur(k,(0,0),5);sm=np.clip(sm*1.5,0,1)[...,None]*1.
kk=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9),np.uint8)).astype(np.float32)/255,(0,0),4),0,1)[...,None]
base=o*(1-kk)+(low+ty*.55)*kk
B=cv2.resize(np.clip(base,0,255).astype(np.uint8),(2560,1440),interpolation=cv2.INTER_LANCZOS4)
cv2.imwrite('cenas/02/cena.jpg',B,[1,94])
fw=np.zeros((512,1536,3),np.float32)  # 3 fogos, 512 px cada, centrados
for i,(x,y,r,b) in enumerate(F):
    R0=int(r*1.15);p=np.zeros((2*R0,2*R0,3),np.float32);d=np.clip(o-cv2.GaussianBlur(base,(0,0),6)-10,0,255)
    ya=max(0,y-R0);p[ya-(y-R0):]=d[ya:y+R0,x-R0:x+R0]
    yy,xx=np.mgrid[-R0:R0,-R0:R0]/R0;rr=np.hypot(xx,yy);p*=np.clip((1-rr)/.12,0,1)[...,None]
    p*=1-(np.clip((yy-.12)/.1,0,1)*np.clip((.10-abs(xx))/.05,0,1)*.85)[...,None]
    fw[:,i*512:(i+1)*512]=cv2.GaussianBlur(cv2.resize(p,(512,512),interpolation=cv2.INTER_CUBIC),(0,0),3.5)
cv2.imwrite('cenas/02/fogos.jpg',np.clip(fw,0,255).astype(np.uint8),[1,94])
# mascara: R = vidro/cortina onde os fogos aparecem; G = pontos de luz; B = corpo
s=lambda p:np.array(p,np.int32)
R=np.zeros((H,W),np.uint8)
cv2.fillPoly(R,[s([(655,0),(800,0),(800,440),(655,470)])],255);cv2.fillPoly(R,[s([(822,0),(1076,0),(1076,440),(822,440)])],255);cv2.fillPoly(R,[s([(1184,0),(1480,0),(1480,500),(1250,540),(1184,470)])],255);cv2.fillPoly(R,[s([(1502,0),(1650,0),(1650,490),(1502,490)])],255)
R=cv2.GaussianBlur(R,(0,0),4)
hv=o.max(2);G=np.zeros((H,W),np.float32)
for x0,y0,x1,y1 in [(345,375,490,480),(1890,30,2048,560)]:
    G[y0:y1,x0:x1]=np.clip((cv2.GaussianBlur(hv,(0,0),1)[y0:y1,x0:x1]-150)/70,0,1)
G=cv2.GaussianBlur(cv2.dilate(G,np.ones((7,7))),(0,0),4)*255
C=np.zeros((H,W),np.uint8)
cv2.fillPoly(C,[s([(430,640),(560,545),(720,480),(900,455),(1080,458),(1190,500),(1270,560),(1290,600),(1200,580),(1100,520),(1000,530),(930,590),(880,660),(840,740),(700,745),(560,730),(450,700)])],255);C=cv2.GaussianBlur(C,(0,0),20)
cv2.imwrite('cenas/02/mask.png',cv2.merge([C,np.clip(G,0,255).astype(np.uint8),R]))
