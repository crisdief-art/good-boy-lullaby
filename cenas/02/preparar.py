"""rodar na raiz: de original.jpg grava cena.jpg e mask.png (R = vidro onde aparecem os fogos, G = cortinas, B = corpo)"""
import cv2,numpy as np
o=cv2.imread('cenas/02/original.jpg');H,W=o.shape[:2];s=lambda p:(np.array(p)*1.024).astype(np.int32)
a,b,c,d=(np.array([1690,618,1786,642])*1.024).astype(int) # placa do radio, sem letras
p=o[b:d,a:c].copy();o[b:d,a:c]=cv2.GaussianBlur(p,(0,0),7)
cv2.imwrite('cenas/02/cena.jpg',cv2.resize(o,(2560,1440),interpolation=cv2.INTER_LANCZOS4),[1,94])
def m(ps,bl):
    x=np.zeros((H,W),np.uint8)
    for q in ps:cv2.fillPoly(x,[s(q)],255)
    return cv2.GaussianBlur(x,(0,0),bl)
R=m([[(822,0),(1076,0),(1076,94),(822,100)],[(822,134),(1076,128),(1076,440),(822,440)],[(1110,0),(1418,0),(1418,78),(1110,90)],[(1110,124),(1418,112),(1418,440),(1110,440)]],2.5)
G=m([[(440,-60),(780,-60),(780,400),(440,400)],[(1460,-60),(1960,-60),(1960,340),(1460,340)]],20)
B=m([[(470,540),(620,490),(800,470),(880,500),(880,620),(920,740),(800,760),(600,770),(540,660)]],26)
cv2.imwrite('cenas/02/mask.png',cv2.merge([B,G,R]))
