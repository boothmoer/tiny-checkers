import json,os,sys
from urllib.request import Request,urlopen
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
Q=[];N=[]
for i in range(32):
 r=i//4;c=(i%4)*2+(r&1);Q.append((r,c));a=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=y=-1;u=r+d;v=c+e
  if 0<=u<8 and 0<=v<8:
   x=u*4+v//2;u=r+2*d;v=c+2*e
   if 0<=u<8 and 0<=v<8:y=u*4+v//2
  a.append((x,y))
 N.append(a)
V=(-200,-100,0,100,200);M=[0]*32;K=[0]*32
for i,(r,c) in enumerate(Q):
 M[i]=r*r+(3 if c in(3,4)else 0)+(6 if r==0 else 0)
 K[i]=4 if c in(2,3,4,5)and 2<=r<=5 else 0
def C(p,i):
 if not p:return 0
 t=V[p+2]
 if p==1:return t+M[i]
 if p==-1:return t-M[31-i]
 if p==2:return t+K[i]
 return t-K[31-i]
def D(i,j):
 r,c=Q[i];s,t=Q[j];return((r+s)//2)*4+((c+t)//2)//2
def P(b,s,i,p,h,o):
 d=(0,1)if s==1 else(2,3)
 if abs(p)==2:d=(0,1,2,3)
 f=0
 for k in d:
  a,l=N[i][k]
  if a>=0 and l>=0 and b[a]*s<0 and b[l]==0:
   f=1;w=h+(l,)
   if abs(p)==1 and((s==1 and Q[l][0]==7)or(s==-1 and Q[l][0]==0)):o.append(w)
   else:
    q=b[a];b[a]=0;b[i]=0;b[l]=p;P(b,s,l,p,w,o);b[a]=q;b[i]=p;b[l]=0
 if not f and len(h)>1:o.append(h)
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:P(b,s,i,p,(i,),o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   d=(0,1)if s==1 else(2,3)
   if abs(p)==2:d=(0,1,2,3)
   for k in d:
    a,_=N[i][k]
    if a>=0 and b[a]==0:o.append((i,a))
 return o
def A(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0;e=-C(p,m[0])
 for k in range(1,len(m)):
  if abs(Q[m[k]][0]-Q[m[k-1]][0])==2:
   j=D(m[k-1],m[k]);e-=C(n[j],j);n[j]=0
  n[m[k]]=p;n[m[k-1]]=0
 r=Q[m[-1]][0]
 if p==1 and r==7:p=2
 elif p==-1 and r==0:p=-2
 n[m[-1]]=p;e+=C(p,m[-1]);return n,e
def E(b):
 t=0
 for i,p in enumerate(b):
  if p:t+=C(p,i)
 return t
T={};L={};H={};O=[0];B=26000;W=100000
def cap(w):
 return sum(1 for x in range(1,len(w))if abs(Q[w[x]][0]-Q[w[x-1]][0])==2)
def R(b,s,a,z,d,e,n):
 O[0]+=1
 if O[0]>B:raise StopIteration
 if n>=40:return 0
 t=e*s
 if t>=z:return z
 if t>a:a=t
 if d<=0:return a
 for w in G(b,s):
  if abs(Q[w[1]][0]-Q[w[0]][0])==2:
   x,f=A(b,w);c=-R(x,-s,-z,-a,d-1,e+f,0)
   if c>=z:return z
   if c>a:a=c
 return a
def S(b,s,d,a,z,y,e,n):
 O[0]+=1
 if O[0]>B:raise StopIteration
 if n>=40:return 0
 if d<=0:return R(b,s,a,z,12,e,n)
 k=(tuple(b),s,d,n);v=T.get(k);t=None
 if v:
  c,f,t=v
  if f==0 or(f==1 and c>=z)or(f==2 and c<=a):return c
 m=G(b,s)
 if not m:return-W+y
 def o(w):
  if w==t:return(0,0,0,0)
  p=b[w[0]];r=Q[w[-1]][0];g=1 if(p==1 and r==7)or(p==-1 and r==0)else 0
  l=1 if w in L.get(y,())else 0
  return(-cap(w),-g,-l,-H.get((w[0],w[-1]),0))
 m.sort(key=o);u=a;v=-W;bm=None
 for w in m:
  x,f=A(b,w);j=0 if abs(Q[w[1]][0]-Q[w[0]][0])==2 else n+1
  c=-S(x,-s,d-1,-z,-a,y+1,e+f,j)
  if c>v:v=c;bm=w
  if v>a:a=v
  if a>=z:
   if not cap(w):
    q=L.setdefault(y,[])
    if w not in q:q.insert(0,w);del q[2:]
    H[(w[0],w[-1])]=H.get((w[0],w[-1]),0)+d*d
   break
 T[k]=(v,0 if u<v<z else(1 if v>=z else 2),bm)
 return v
def F(b,s,g,n):
 O[0]=0;T.clear();L.clear();H.clear();e=E(b);r=g[0];w=list(g)
 try:
  for d in range(1,13):
   q=None;v=-W;a=-W
   for m in w:
    x,f=A(b,m);j=0 if abs(Q[m[1]][0]-Q[m[0]][0])==2 else n+1
    c=-S(x,-s,d-1,-W,-a,1,e+f,j)
    if c>v:v=c;q=m
    if c>a:a=c
   r=q
   if r in w:w.remove(r);w.insert(0,r)
   if O[0]>B:break
 except StopIteration:pass
 return r
def J(p,o):
 q=Request(U+p,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 with urlopen(q)as r:return json.load(r)
def Y(s):return(int(s[1])-1)*4+(ord(s[0])-97)//2
def X(i):
 r,c=Q[i];return"abcdefgh"[c]+str(r+1)
while 1:
 g=J("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f=g["position"].split();b=[(0,1,2,-1,-2)[".bBwW".index(x)]for x in f[0]];s=1 if f[1]=="b" else-1;n=int(f[2])
  l=[]
  for m in g["legal_moves"]:l.append(tuple(Y(m[i:i+2])for i in range(0,len(m),2)))
  w=F(b,s,l,n)if len(l)>1 else l[0]
  g=J("/move",{"game":g["game"],"move":"".join(X(i)for i in w)})
