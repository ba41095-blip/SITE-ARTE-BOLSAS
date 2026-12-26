import numpy as np,cv2
from PIL import Image,ImageFilter
S='/tmp/claude-0/s/442744550320/scratchpad/stock/'
P='/home/user/SITE-ARTE-BOLSAS/assets/fotos-produtos/simulados/'
O='/home/user/SITE-ARTE-BOLSAS/assets/banners/segundo-site/'
import os;os.makedirs(O,exist_ok=True)
def ab(i,flip=False):
    im=Image.open(S+i+'.jpg').convert('RGB');return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
def sz(im,h=None,w=None):
    if h:return im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
    return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
def sv(im,n):im.save(O+n+'.jpg',quality=88,optimize=True,progressive=True);print(n,im.size,os.path.getsize(O+n+'.jpg')//1024,'KB')
def esq(im,faixa,extra):
    "estende o fundo para a esquerda esticando a faixa limpa"
    f=im.crop((0,0,faixa,im.height)).filter(ImageFilter.GaussianBlur(1)).resize((faixa+extra,im.height),Image.BICUBIC)
    r=Image.new('RGB',(im.width+extra,im.height));r.paste(im,(extra,0));r.paste(f,(0,0));return r
def rampa(im,x0,x1,cor,a0,a1,eixo=1):
    a=np.asarray(im).astype(float);n=a.shape[eixo];t=np.clip((np.arange(n)-x0)/(x1-x0),0,1);t=t*t*(3-2*t);k=a0+(a1-a0)*t
    k=k[None,:,None] if eixo==1 else k[:,None,None]
    a=a*(1-k)+np.array(cor,float)*k;return Image.fromarray(np.clip(a,0,255).astype('uint8'))
PR=(12,12,13)
def cel(im,y,h=1750,ini=.52,fim=.76):
    c=Image.new('RGB',(1080,h),PR);c.paste(im,(0,y));e=y+im.height
    return rampa(c,int(h*ini),min(int(h*fim),e),PR,0,1,0)
def estudio(W,H,luz=(.66,.5),chao=None):
    yy,xx=np.mgrid[0:H,0:W].astype(float);d=np.hypot((xx/W-luz[0])*1.1,(yy/H-luz[1])*.8);k=np.clip(1-d/.8,0,1)[...,None]
    c=np.array([226,226,229.])*(1-k)+np.array([245,245,246.])*k
    if chao:t=np.clip((yy-chao)/24,0,1)[...,None];c-=t*np.array([10,10,10.])
    c+=np.random.default_rng(1).normal(0,.8,(H,W))[...,None];return Image.fromarray(np.clip(c,0,255).astype('uint8'))
def sombra(tam,obj,x,y,alt):
    "a sombra acompanha a borda de baixo da peca, coluna a coluna: contato firme, meia sombra e difusa (luz da esquerda)"
    W,H=tam;h,w=obj.shape;tem=obj.any(0);yb=np.where(tem,h-1-obj[::-1].argmax(0),0).astype(float);fim=np.percentile(yb[tem],98);k=alt/560
    peso=np.where(tem,np.exp(-np.maximum(fim-yb,0)/(16*k)),0);yb=np.where(tem,yb,fim)
    T=np.zeros((H,W));O=np.zeros((H,W));yy=np.arange(H)[:,None]
    x0,x1=max(x,0),min(x+w,W);y0,y1=max(y,0),min(y+h,H);O[y0:y1,x0:x1]=obj[y0-y:y1-y,x0-x:x1-x]
    for dy,dx,esp,bx,by,op in((0,0,7,3,2.2,.85),(5,7,20,12,6,.55),(16,24,56,38,17,.42)):
        L=np.zeros((H,W));c=yb[x0-x:x1-x]+y+dy*k;L[:,x0:x1]=np.clip(1-np.abs(yy-c[None])/(esp*k),0,1)**.6*peso[None,x0-x:x1-x]
        L=np.roll(L,int(dx*k),1);L=cv2.GaussianBlur(L,(0,0),sigmaX=bx*k,sigmaY=by*k);T=1-(1-T)*(1-L*op)
    O=cv2.GaussianBlur(cv2.erode(O,np.ones((3,3))),(0,0),1);return (T*(1-O))[...,None]
def w_min(o):return o.size*.004
def mult(bg,slug,cx,base,alt):
    im=Image.open(P+slug+'.jpg').convert('RGB');a=np.asarray(im).astype(float);m=np.abs(a-244).max(2)>14
    ys,xs=np.where(m);q=lambda v,p:int(np.percentile(v,p));bb=(max(xs.min()-6,0),max(ys.min()-6,0),min(xs.max()+6,1200),min(ys.max()+6,1200))
    im=im.crop(bb);im=im.resize((round(im.width*alt/im.height),alt),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1,30,2))
    x=int(cx-im.width/2);y=base-alt;B=np.asarray(bg).astype(float);x0,y0=max(x,0),max(y,0);x1,y1=min(x+im.width,bg.width),min(y+alt,bg.height)
    f=np.clip(np.asarray(im).astype(float)/243.5,0,1)[y0-y:y1-y,x0-x:x1-x]
    v=np.asarray(im).astype(float);obj=((v.max(2)-v.min(2)>34)|(v.min(2)<95)).astype('uint8')
    obj=cv2.morphologyEx(cv2.morphologyEx(obj,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((9,9)))
    n_,l_,st_,_=cv2.connectedComponentsWithStats(obj);obj=np.isin(l_,[i for i in range(1,n_) if st_[i,4]>w_min(obj)]).astype(float)
    s=sombra(bg.size,obj,x,y,alt)
    B=B*(1-s*np.array([1.,.98,.92]));B[y0:y1,x0:x1]*=f;return Image.fromarray(np.clip(B,0,255).astype('uint8')),im.width
def linha(W,H,itens,base,x0,x1,luz,chao):
    "distribui os produtos entre x0 e x1 com respiro igual"
    ws=[]
    t=estudio(200,200)
    for s,a in itens:ws.append(mult(estudio(1400,1300),s,700,1250,a)[1])
    g=(x1-x0-sum(ws))/(len(ws)-1);bg=estudio(W,H,luz,chao);x=x0
    print('respiro',round(g))
    for (s,a),w in zip(itens,ws):bg,_=mult(bg,s,x+w/2,base,a);x+=w+g
    return bg
def todos():
    # destaque 1 femininas
    im=sz(ab('218820731'),h=1400);im=esq(im,330,640).crop((0,170,2400,1250));sv(im,'femininas-desktop')
    im=sz(ab('218820731'),h=1480);x=int(.535*im.width-540);sv(cel(im.crop((x,60,x+1080,1480)),0,ini=.50),'femininas-celular')
    # 2 escolares
    im=sz(ab('518230479',True),h=1300);im=esq(im,430,560).crop((0,60,2400,1140)) if True else im;sv(im,'escolares-desktop')
    im=sz(ab('518230479'),h=1250);x=int(.31*im.width-540);x=max(x,0);sv(cel(im.crop((x,0,x+1080,1250)),0,ini=.56,fim=.71),'escolares-celular')
    # 3 masculinas
    im=sz(ab('305273462'),w=2480);sv(im.crop((80,500,2480,1580)),'masculinas-desktop')
    im=sz(ab('305273462'),h=1800);x=int(.755*im.width-540);sv(cel(im.crop((x,500,x+1080,1800)),0,ini=.68,fim=.74),'masculinas-celular')
    # 4 viagem
    im=sz(ab('463654558',True),w=2400).crop((0,440,2400,1520));sv(rampa(im,300,1500,(250,250,250),.88,0),'viagem-desktop')
    im=sz(ab('463654558'),h=1420);sv(cel(im.crop((0,170,1080,1420)),0,ini=.60,fim=.71),'viagem-celular')
    # dupla vertical
    im=sz(ab('1875309123'),w=1040);im=esq(im,60,80);im=esq(im.transpose(0),50,80).transpose(0);im=im.crop((0,110,1200,1560));c=Image.new('RGB',(1200,1500),PR);c.paste(im,(0,0));sv(rampa(c,1080,1400,PR,0,.94,0),'dupla-masculinas')
    im=sz(ab('495929234'),h=1290);x=int(.49*im.width-600);c=Image.new('RGB',(1200,1500),PR);c.paste(im.crop((x,60,x+1200,1290)),(0,0));sv(rampa(c,1060,1225,PR,0,1,0),'dupla-viagem')
    # dupla deitada
    im=sz(ab('352400081'),h=1000);sv(im.crop((im.width-1450,0,im.width-50,1000)),'dupla-acessorios')
    im=sz(ab('280518722',True),h=1000);sv(im.crop((0,0,1400,1000)),'dupla-beleza')
    # faixas
    sv(linha(2400,760,[('escolar-celeste',480),('escolar-colorida',530),('escolar-laranja',500)],680,950,2330,(.7,.5),600),'faixa-escolares-desktop')
    sv(linha(1080,1200,[('escolar-celeste',500),('escolar-colorida',560)],1110,60,1020,(.5,.65),1000),'faixa-escolares-celular')
    im=sz(ab('511571757'),w=1860).crop((0,150,1860,910));c=Image.new('RGB',(2400,760),(214,214,216));m=np.clip((np.arange(1860)-20)/420,0,1);m=(m*m*(3-2*m)*255).astype('uint8');c.paste(im,(540,0),Image.fromarray(np.tile(m,(760,1))));sv(c,'faixa-joias-desktop')
    for n,s,a in[('dep-femininas','bolsa-sino-caramelo',640),('dep-masculinas','pasta-lona-couro',560),('dep-viagem','bolsa-viagem-azul',480),('dep-escolares','escolar-colorida',660),('dep-joias','argolas',460)]:
        sv(mult(estudio(900,900,(.5,.45),700),s,450,770 if a>470 else 700,a)[0],n)
    im=sz(ab('511571757'),h=900);im=im.crop((im.width-1080,0,im.width,900));c=Image.new('RGB',(1080,1200));c.paste(im,(0,0));c.paste(im.crop((0,860,1080,900)).filter(ImageFilter.GaussianBlur(2)).resize((1080,340),Image.BICUBIC),(0,860));sv(c,'faixa-joias-celular')
if __name__=='__main__':
    todos()
    import glob
    f=sorted(glob.glob(O+'*.jpg'));V=Image.new('RGB',(1800,1900),'white');x=y=0;rh=0
    for p in f:
        im=Image.open(p);im.thumbnail((590,300))
        if x+im.width>1800:x=0;y+=rh+8;rh=0
        V.paste(im,(x,y));x+=im.width+8;rh=max(rh,im.height)
    V.crop((0,0,1800,y+rh)).save('/tmp/claude-0/s/442744550320/scratchpad/bs/v.png')
