import json,os,urllib.request as uq
SQ=[((i%4)*2+(i//4)%2,i//4)for i in range(32)]
IX={c:i for i,c in enumerate(SQ)}
MD=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
ST=[[-1]*4 for _ in range(32)]
for s,(f,r) in enumerate(SQ):
 for d,(df,dr) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  m=IX.get((f+df,r+dr))
  if m is not None:ST[s][d]=m
def pm(s):
 f,r=SQ[s];v=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 return v
PM=[pm(s)for s in range(32)]
PK=[2*(3*(min(SQ[s][0],7-SQ[s][0])+min(SQ[s][1],7-SQ[s][1]))-6)for s in range(32)]
VL=(0,100,300,-100,-300)
def ev(b):
 s=0;mt=0;n=0
 for i,p in enumerate(b):
  if p:
   s+=VL[p]+(PM[i],PK[i],-PM[31-i],-PK[i])[p-1];mt+=VL[p];n+=1
 t=mt*(24-n)
 return s+(t//96 if t>=0 else-((-t)//96))
def cf(b,s,p,ph,cp,o):
 ex=False
 for d in MD[p]:
  m=ST[s][d]
  if m<0:continue
  l=ST[m][d]
  if l<0:continue
  v=b[m]
  if v==0 or (v<3)==(p<3) or b[l]:continue
  b[m]=0;b[s]=0;b[l]=p;ex=True
  if(p==1 and l>=28)or(p==3 and l<4):o.append((ph+[l],cp+[m]))
  else:cf(b,l,p,ph+[l],cp+[m],o)
  b[m]=v;b[s]=p;b[l]=0
 if not ex and len(ph)>1:o.append((ph,cp))
def gn(b,sd):
 o=[]
 for s,p in enumerate(b):
  if p and (p<3)==(sd>0):cf(b,s,p,[s],[],o)
 if o:return o
 for s,p in enumerate(b):
  if p and (p<3)==(sd>0):
   for d in MD[p]:
    t=ST[s][d]
    if t>=0 and not b[t]:o.append(([s,t],[]))
 return o
def mk(b,m):
 ph,cp=m;og=b[ph[0]];tk=[b[c]for c in cp];b[ph[0]]=0
 for c in cp:b[c]=0
 p=og;e=ph[-1]
 if p==1 and e>=28:p=2
 elif p==3 and e<4:p=4
 b[e]=p;return tk,og
def um(b,m,tk,og):
 ph,cp=m;b[ph[-1]]=0;b[ph[0]]=og
 for c,v in zip(cp,tk):b[c]=v
I=10**9
TT={};HI=[0]*1024;ND=0;CP=12000
class AB(Exception):pass
def sr(b,sd,dp,a,bt,pl,q,gp):
 global ND;ND+=1
 if ND&511==0 and ND>CP:raise AB
 if q>=40 or gp>=400:return 0
 mv=gn(b,sd)
 if not mv:return-100000+pl
 if dp<=0 and not mv[0][1]:return ev(b)*sd
 key=None;tm=None
 if dp>0:
  key=(bytes(b),sd,q);e=TT.get(key)
  if e:
   ed,vv,ef,em=e;tm=em
   if ed>=dp:
    if ef==0:return vv
    if ef==1:a=max(a,vv)
    else:bt=min(bt,vv)
    if a>=bt:return vv
 def ok(m):
  p,cp=m
  if p==tm:return(3,0)
  if cp:return(2,sum(abs(VL[b[c]])for c in cp))
  return(1,HI[p[0]*32+p[-1]])
 mv.sort(key=ok,reverse=True)
 bs=-I;bm=None;aa=a
 for m in mv:
  tk,og=mk(b,m)
  v=-sr(b,-sd,dp-1,-bt,-aa,pl+1,0 if m[1] else q+1,gp+1)
  um(b,m,tk,og)
  if v>bs:bs=v;bm=m[0]
  if v>aa:aa=v
  if aa>=bt:
   if not m[1]:HI[m[0][0]*32+m[0][-1]]+=dp*dp
   break
 if key is not None:TT[key]=(dp,bs,1 if bs>=bt else 2 if bs<=a else 0,bm)
 return bs
def pp(pos):
 w=pos.split()
 return['.bBwW'.index(c)for c in w[0]],1 if w[1]=='b' else-1,int(w[2])
def pv(mv):
 p=[IX[(ord(mv[i])-97,int(mv[i+1])-1)]for i in range(0,len(mv),2)]
 cp=[]
 for a,c in zip(p,p[1:]):
  fa,ra=SQ[a];fc,rc=SQ[c]
  if abs(rc-ra)==2:cp.append(IX[((fa+fc)//2,(ra+rc)//2)])
 return p,cp
def ms(p):return''.join(chr(97+SQ[s][0])+str(SQ[s][1]+1)for s in p)
def ch(b,sd,legal,q,gp,cap):
 global ND,CP;CP=cap
 if len(legal)<2:return legal
 cd=[pv(m)for m in legal]
 ND=0;od=cd[:];bo=od[:];dp=1
 while dp<=60:
  sc=[];a=-I
  try:
   for m in od:
    tk,og=mk(b,m)
    v=-sr(b,-sd,dp-1,-I,-a if a>-I else I,1,0 if m[1]else q+1,gp+1)
    um(b,m,tk,og);sc.append((v,m))
    if v>a:a=v
  except AB:break
  sc.sort(key=lambda t:-t[0]);od=[m for _,m in sc];bo=od[:];dp+=1
  if ND>CP:break
 return[ms(m[0])for m in bo]
def main():
 U=os.environ["MAKEFUN_ENV_URL"]
 def post(p,d):
  try:
   return json.loads(uq.urlopen(uq.Request(U+p,json.dumps(d).encode(),{"Content-Type":"application/json"})).read())
  except Exception:return None
 mm=0;gd=0
 while True:
  g=post("/game",{})
  if not g or g["status"]=="done":break
  while g and g["status"]=="your_move":
   b,sd,q=pp(g["position"])
   par=46*(gd+1)
   cap=17000 if mm<par-24 else 8000 if mm>par+24 else 12000
   nx=None
   for m in ch(b,sd,g["legal_moves"],q,g["plies"],cap):
    nx=post("/move",{"game":g["game"],"move":m});mm+=1
    if nx:break
   if not nx:
    post("/resign",{"game":g["game"]});g=post("/game",{});break
   g=nx
  gd+=1
main()
