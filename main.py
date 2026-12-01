import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
MR=(0,2,4,7,11,16,24,34)
CF=(0,1,2,3,3,2,1,0)
NL=15000
ND=0
class A(Exception):pass
def rc(i):
 r=i>>2
 return r,(i&3)*2+(r&1)
def si(n):
 return (int(n[1])-1)*4+(ord(n[0])-97)//2
def jp(b,i,p,s,pa,cp,o):
 r,c=rc(i);f=0
 ds=(s,) if p*p==1 else(-1,1)
 for dr in ds:
  for dc in(-1,1):
   r2=r+2*dr;c2=c+2*dc
   if 0<=r2<8 and 0<=c2<8:
    j1=(r+dr)*4+((c+dc)>>1);j2=r2*4+(c2>>1)
    if b[j1]*s<0 and not b[j2]:
     f=1;q=b[j1];b[i]=0;b[j1]=0;b[j2]=p
     if p*p==1 and r2==(7 if s>0 else 0):o.append((pa+(j2,),cp+(j1,)))
     else:jp(b,j2,p,s,pa+(j2,),cp+(j1,),o)
     b[i]=p;b[j1]=q;b[j2]=0
 if not f and cp:o.append((pa,cp))
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,p,s,(i,),(),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   r,cc=rc(i);ds=(s,) if p*p==1 else(-1,1)
   for dr in ds:
    for dc in(-1,1):
     r2=r+dr;c2=cc+dc
     if 0<=r2<8 and 0<=c2<8:
      j=r2*4+(c2>>1)
      if not b[j]:m.append(((i,j),()))
 return m
def ev(b):
 t=0;nb=0;nw=0
 for i,p in enumerate(b):
  if p:
   r,c=rc(i)
   if p>0:
    nb+=1;t+=100+MR[r]+CF[c] if p==1 else 175+3*(CF[r]+CF[c])
   else:
    nw+=1;t-=100+MR[7-r]+CF[c] if p==-1 else 175+3*(CF[r]+CF[c])
 if nb>nw and nw<=3 or nw>nb and nb<=3:
  X=[];Y=[]
  for i,p in enumerate(b):
   if p:
    r,c=rc(i)
    if p>0:X.append((r,c))
    else:Y.append((r,c))
  if nb>nw:
   for r,c in Y:t+=8*max(abs(2*r-7),abs(2*c-7))
   for r,c in X:t+=2*(14-min(abs(r-a)+abs(c-d) for a,d in Y))
  else:
   for r,c in X:t-=8*max(abs(2*r-7),abs(2*c-7))
   for r,c in Y:t-=2*(14-min(abs(r-a)+abs(c-d) for a,d in X))
 return t
def do(b,m,s):
 pa,cp=m;p=b[pa[0]];b[pa[0]]=0;v=[]
 for j in cp:v.append(b[j]);b[j]=0
 r=pa[-1]>>2;q=2*s if p*p==1 and r==(7 if s>0 else 0) else p
 b[pa[-1]]=q
 return(p,v)
def un(b,m,u):
 pa,cp=m;p,v=u;b[pa[-1]]=0;b[pa[0]]=p
 for j,x in zip(cp,v):b[j]=x
def qs(b,s,a,bb,q):
 global ND
 ND+=1
 if ND>NL:raise A
 ms=gn(b,s)
 if not ms:return-10000
 cp=[m for m in ms if m[1]]
 if not cp:
  v=s*ev(b)
  if v>=bb:return bb
  return v if v>a else a
 if q>8:return s*ev(b)
 cp.sort(key=lambda m:-len(m[1]))
 for m in cp:
  u=do(b,m,s);v=-qs(b,-s,-bb,-a,q+1);un(b,m,u)
  if v>a:a=v
  if a>=bb:break
 return a
def sr(b,s,d,a,bb):
 global ND
 ND+=1
 if ND>NL:raise A
 ms=gn(b,s)
 if not ms:return-10000-d
 if d<=0:return qs(b,s,a,bb,0)
 ms.sort(key=lambda m:(-len(m[1]),-(m[0][-1]>>2)*s))
 w=-99999
 for m in ms:
  u=do(b,m,s);v=-sr(b,-s,d-1,-bb,-a);un(b,m,u)
  if v>w:w=v
  if w>a:a=w
  if a>=bb:break
 return w
def ch(pos,lg):
 if len(lg)==1:return lg[0]
 ps=pos.split();b=[0]*32
 for i,x in enumerate(ps[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(x,0)
 s=1 if ps[1]=='b' else-1
 cs=[]
 for mv in lg:
  q=[mv[i:i+2] for i in range(0,len(mv),2)]
  pa=tuple(si(x) for x in q);cp=[]
  for k in range(len(q)-1):
   if abs(int(q[k+1][1])-int(q[k][1]))==2:
    cp.append(((int(q[k][1])+int(q[k+1][1]))//2-1)*4+((ord(q[k][0])+ord(q[k+1][0]))//2-97)//2)
  cs.append((mv,(pa,tuple(cp))))
 cs.sort(key=lambda t:(-len(t[1][1]),-(t[1][0][-1]>>2)*s))
 n=sum(1 for p in b if p)
 X=8 if n<=6 else 7
 global ND
 ND=0;bm=cs[0][0]
 for D in range(3,X+1):
  bv=-99999;a=-99999;cm=None
  try:
   for mv,m in cs:
    u=do(b,m,s);v=-sr(b,-s,D-1,-99999,-a);un(b,m,u)
    if v>bv:bv=v;cm=mv
    if v>a:a=v
  except A:break
  if cm:bm=cm
 return bm
def post(p,y):
 r=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as z:return json.load(z)
 except Exception as e:
  sys.exit(f"{p}: {e}")
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
