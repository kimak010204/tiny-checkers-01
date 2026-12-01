import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
N=[];S=[]
for i in range(32):
 r,c=i//4,(i%4)*2+(i//4&1);s=[];n=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,c+b
  if 0<=x<8 and 0<=y<8 and(x+y)%2==0:
   j=x*4+(y//2 if x%2==0 else(y-1)//2);s.append(j);x+=a;y+=b
   if 0<=x<8 and 0<=y<8:n.append((j,x*4+(y//2 if x%2==0 else(y-1)//2)))
 S.append(s);N.append(n)
M=[0]*32;K=[0]*32
for i in range(32):
 r,c=i//4,(i%4)*2+(i//4&1)
 M[i]=(0,4,9,15,22,30,40,0)[r]+(2 if c in(3,4)else 0)+(6 if r==0 else 0)
 K[i]=int(3-abs(c-3.5))*3+int(3-abs(r-3.5))*2
T={};L=[[]for _ in range(64)];H={};D=[0];B=28000
class A(Exception):pass
def P(p):
 return[0 if q=='.'else 1 if q=='b'else 2 if q=='B'else-1 if q=='w'else-2 for q in p.split()[0]]
def J(b,i,p,c,o,s):
 q=b[i];r=i//4;f=N[i]if q==2*s else[x for x in N[i]if(x[1]//4-r)*s>0];a=0
 for m,l in f:
  if b[m]and b[m]*s<0 and b[l]==0:
   a=1;w=b[:];w[l],w[i],w[m]=q,0,0;z=q==s and(l//4==7 if s==1 else l//4==0)
   if z:w[l]=2*s;o.append((p+(l,),c+(m,)))
   else:J(w,l,p+(l,),c+(m,),o,s)
 if not a and c:o.append((p,c))
def G(b,s):
 o=[]
 for i,q in enumerate(b):
  if q*s>0:J(b,i,(i,),(),o,s)
 if o:return o
 for i,q in enumerate(b):
  if q*s>0:
   r=i//4
   for j in S[i]:
    if b[j]==0 and(q==2*s or(j//4-r)*s>0):o.append(((i,j),()))
 return o
def Y(b,m,s):
 w=b[:];q=w[m[0][0]];w[m[0][0]]=0
 for c in m[1]:w[c]=0
 l=m[0][-1];w[l]=2*s if q==s and(l//4==7 if s==1 else l//4==0)else q
 return w
def E(b,s):
 a=c=n=0
 for i,q in enumerate(b):
  if q:
   n+=1;v=100 if abs(q)==1 else 175;t=(M[i]if q>0 else M[31-i])if abs(q)==1 else(K[i]if q>0 else K[31-i])
   if q>0:a+=v;c+=t
   else:a-=v;c-=t
 e=a+c
 if n<=8:e+=a*(10-n)//20
 return e*s
def Q(b,s,a,e,d):
 D[0]+=1
 if D[0]>B:raise A
 t=E(b,s)
 if t>=e:return e
 if t>a:a=t
 if d<=0:return a
 m=G(b,s)
 if not m:return-100000
 if m[0][1]==():return a
 m.sort(key=lambda v:-sum(100 if abs(b[c])==1 else 175 for c in v[1]))
 for v in m:
  x=-Q(Y(b,v,s),-s,-e,-a,d-1)
  if x>=e:return e
  if x>a:a=x
 return a
def F(b,s,d,a,e,p):
 D[0]+=1
 if D[0]>B:raise A
 if d<=0:return Q(b,s,a,e,16)
 k=(tuple(b),s);t=T.get(k)
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=e:return e
  if t[1]==2 and t[2]<=a:return a
 m=G(b,s)
 if not m:return-100000+p
 def z(v):
  x=0
  for c in v[1]:x+=100 if abs(b[c])==1 else 175
  l=v[0][-1]
  if abs(b[v[0][0]])==1 and(l//4==7 if s==1 else l//4==0):x+=60
  if t and v[0]==t[3]:x+=10000
  if(v[0][0],l)in L[p]:x+=500
  return-(x+min(H.get((s,v[0][0],l),0),400))
 m.sort(key=z)
 w=None;v=-10**9;f=2;g=1
 for mv in m:
  if g:x=-F(Y(b,mv,s),-s,d-1,-e,-a,p+1)
  else:
   x=-F(Y(b,mv,s),-s,d-1,-a-1,-a,p+1)
   if x>a and x<e:x=-F(Y(b,mv,s),-s,d-1,-e,-a,p+1)
  g=0
  if x>v:v=x;w=mv[0]
  if x>a:a=x;f=0
  if a>=e:
   f=1
   if not mv[1]:
    y=(mv[0][0],mv[0][-1])
    if y not in L[p]:L[p]=[y]+L[p][:1]
    H[(s,y[0],y[1])]=H.get((s,y[0],y[1]),0)+d*d
   break
 T[k]=(d,f,v,w)
 return v
def C(p,l,s):
 b=P(p)
 if len(l)==1:return l[0]
 m=G(b,s);D[0]=0;u=m[0]
 try:
  for d in range(1,17):
   a=-10**9;cur=None
   for mv in sorted(m,key=lambda x:0 if x[0]==u[0]else 1):
    v=-F(Y(b,mv,s),-s,d-1,-10**9,-a,1)
    if v>a:a=v;cur=mv
   if cur:u=cur
 except A:pass
 n="".join("abcdefgh"[(x%4)*2+(x//4&1)]+str(x//4+1)for x in u[0])
 return n if n in l else l[0]
def R(t,y):
 q=urllib.request.Request(U+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q)as r:return json.load(r)
while True:
 g=R("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=1 if g["colour"]=="black"else-1
  g=R("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],s)})
 print("game",g["game"],g["outcome"],g["opponent_name"],file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
