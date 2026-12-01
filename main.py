import json as J,os,urllib.request as U
M=2**32-1;I=30000;W=25000;S=0x666600;Z=0x66000;A=0xe0e0e0e;C=A<<3;B=C>>8;D=A-14
Q=int.bit_count;L=int.bit_length
R=[(i,r:=i>>2,i%4*2+r%2)for i in range(32)]
N=[chr(97+f)+str(r+1)for i,r,f in R]
T=[[[(1<<(r+s)*4+(f+d>>1),t:=i+8*s+d,1<<t)for s in x for d in(-1,1)if 0<=r+2*s<8>f+2*d>=0]for i,r,f in R]for x in((1,),(-1,),(1,-1))]
def parse(p):s,c,n=p.split();return*(sum((h in t)<<i for i,h in enumerate(s))for t in('bB','wW','BW')),c>'b',int(n)
def Y(b,w,k,s):
 u,d,o=(w&k,w,b)if s else(b,b&k,w);e=M^b^w
 return u&(((e>>5&B|e>>3&A)&o)>>4|(t:=e>>4&o)>>5&B|t>>3&A)|d&(((e<<5&D|e<<3&C)&o)<<4|(t:=e<<4&o)<<5&D|t<<3&C)
def K(b,w,k,s,j,r=0):
 o=(w,b)[s];f=15<<28-28*s;O=[]
 def X(q,o,c,p):
  z=0
  for m,d,t in U[q]:
   if o&m and e&t:
    z=1;a=c|m;u=p and p+N[d]
    if t&f>0==g or not X(d,o^m,a,u):O.append((x,t,a,u)[:3+r])
  return z
 while j:x=j&-j;j^=x;q=L(x)-1;e=M^b^w|x;g=k&x;U=T[g and 2 or s];X(q,o,0,r and N[q])
 return O
def F(b,w,k,s,r=0):
 u,d=(w&k,w)if s else(b,b&k);e=M^b^w;O=[]
 for v,q,h,z in(u,1,4,M),(u,1,3,A),(u,1,5,B),(d,0,4,M),(d,0,3,C),(d,0,5,D):
  t=(e>>h if q else e<<h)&v&z
  while t:x=t&-t;t^=x;O+=[(x,x<<h if q else x>>h,0)]
 return[(x,y,0,N[L(x)-1]+N[L(y)-1])for x,y,_ in O]if r else O
def gen_legal_strings(p):b,w,k,s,_=parse(p);j=Y(b,w,k,s);return[m[3]for m in(K(b,w,k,s,j,1)if j else F(b,w,k,s,1))]
def ev(b,w,k,s,n,y,p=0):
 g=b&k;m=b^g;X=w&k;q=w^X;e=M^b^w
 u=e>>4|e>>3&A|e>>5&B;d=e<<4|e<<3&C|e<<5&D
 a=Q(b&u|g&d);z=Q(w&d|X&u)
 if(h:=(a,z)[s]<1)or p>399:return h*(y-I)
 i,j=Q(b),Q(w);t=i+j;v=(i-j)*100+(Q(g)-Q(X))*75
 c=(a-z)*4+v+(Q(b&S)-Q(w&S))*8+(Q(b&Z)-Q(w&Z))*5+int(v*(24-t)/48);h=0
 for o in 6,12,18,25,36,54:h+=4;c+=o*(Q(m>>h&15)-Q(q>>28-h&15))
 if k:
  for o,h in(8,S),(3,Z),(6,0x88442211),(-10,0xf181818f),(-6,1<<31|1):c+=o*(Q(g&h)-Q(X&h))
 if q:c+=Q(m&15)*10+12*(m&6==6)+6*(m&7==7)+Q(m&u&15<<24)*20
 if m:r=q>>28;c-=Q(r)*10+12*(r&6==6)+6*(r&14==14)+Q(q&d&240)*20
 if t<11 and abs(v)>79:
  x,o,h=(g,w,4)if v>0 else(X,b,-4)
  if x and o:c+=h*sum(14-min(abs(r-a)+abs(f-z)for l,a,z in R if o>>l&1)for i,r,f in R if x>>i&1)
 c=(c,-c)[s]+3;return int(c*(40-n)/24)if n>16 else c
def search_move(p,plies=0,budget=12000):
 b,w,k,s,n=parse(p);j=Y(b,w,k,s);q=K(b,w,k,s,j,1)if j else F(b,w,k,s,1)
 if len(q)<2:return q[0][3],0,0,0
 t={};X={};h={};c=[0];z=0
 def G(b,w,k,s,n,p,d,y,a,B):
  c[0]+=1
  if z and c[0]>=budget:raise TabError
  if n>39:return 0
  j=Y(b,w,k,s)
  if d<1 and not j:return ev(b,w,k,s,n,y,p)
  o=a;u=0
  if d:
   g=b,w,k,s,n*(n>19)
   if(e:=t.get(g)):
    E,H,O,u=e
    if E>=d and y:
     O+=y*(O<-W)-y*(O>W)
     if H==1:a=max(a,O)
     if H>1:B=min(B,O)
     if H<1 or a>=B:return O
  f=15<<28-28*s;v=K(b,w,k,s,j)if j else F(b,w,k,s);l=len(v)
  if l<1 or p>399:return(l<1)*(y-I)
  J,L=X.get(y,(0,0))
  if l>1:v.sort(key=lambda m:-(1e9*(m==u)+(m[1]&f>0==k&m[0])*(3 if j else 9e5)+(Q(m[2])*5+Q(m[2]&k)*2 if j else 3e5*(m==J)+2e5*(m==L)+h.get((s,m),0)+10*(m[1]&S>0))))
  D=d and d-1+(l==1 and y<28);e=-I-1;M=v[0]
  for i,m in enumerate(v):
   x,q,r=m;P=q&f>0==k&x
   A=((b^r,w^x^q)if s else(b^x^q,w^r))+(k&~r&~x|q*(k&x|P>0),s^1,r<1 and n+1,p+1)
   if i:
    R=D-(y and D>2<i and r+P<1 and m not in(J,L))
    V=-G(*A,R,y+1,-a-1,-a)
    if V>a and R<D:V=-G(*A,D,y+1,-a-1,-a)
   if not i or a<V<B:V=-G(*A,D,y+1,-B,-a)
   if V>e:e,M=V,m
   if V>a:a=V
   if a>=B:
    if y>0==r:
     if J!=m:X[y]=m,J
     h[s,m]=h.get((s,m),0)+d*d
    break
  if d and d>=(t.get(g)or(0,))[0]:t[g]=d,(e>=B)+2*(e<=o),e+y*(e>W)-y*(e<-W),M
  return e
 O={m[:3]:m[3]for m in q};u=q[0][3];e=D=0;g=b,w,k,s,n*(n>19)
 for d in range(1,40):
  z=d>1
  try:e=G(b,w,k,s,n,plies,d,0,-I,I);u,D=O[t[g][3]],d
  except TabError:break
  if abs(e)>W:break
 return u,e,D,c[0]
jumpers,gen_caps,gen_steps=Y,K,F
if __name__=='__main__':
 u=os.getenv('MAKEFUN_ENV_URL').rstrip('/')
 O=lambda q,b:J.load(U.urlopen(U.Request(u+q,J.dumps(b).encode(),{'Content-Type':'application/json'})))
 while(g:=O('/game',{}))['status']!='done':
  while g['status']=='your_move':g=O('/move',{'game':g['game'],'move':search_move(g['position'],g.get('plies',0))[0]})
