import json,os,sys,urllib.request as R
U=os.getenv('MAKEFUN_ENV_URL')or sys.exit(1)
S,J,NM=[],[],[];DS=(range(4),(2,3),(0,1));Y=lambda z:z[5];M=0xFFFFFFFF;BC=int.bit_count
NW=lambda x:(x&0xE0E0E0E)<<3|(x&0xF0F0F0)<<4
NE=lambda x:(x&0xF0F0F0F)<<4|(x&0x707070)<<5
SW=lambda x:(x&0xF0F0F0F0)>>4|(x&0xE0E0E00)>>5
SE=lambda x:(x&0x70707070)>>3|(x&0xF0F0F00)>>4
DT=((NW,NE,SW,SE),(SW,SE,NW,NE))
for i in range(32):
 r,c=i//4,(i%4)*2+i//4%2;NM.append('abcdefgh'[c]+str(r+1));a,b=[],[]
 for d,e in((-1,-1),(-1,1),(1,-1),(1,1)):x,y=r+d,c+e;n=x*4+y//2 if 0<=x<8 and 0<=y<8 else-1;a.append(n);x+=d;y+=e;b.append((n,x*4+y//2)if 0<=x<8 and 0<=y<8 else(-1,-1))
 S.append(tuple(a));J.append(tuple(b))
def P(t):
 q=[0]*4
 for i,c in enumerate(t[:32]):
  if c!='.':q['bBwW'.index(c)]|=1<<i
 w=t.split();return*q,w[1]!='b',int(w[2])
def CK(m,k,o,p,s):
 f,g,h,j=DT[s];w=m|k;fo=o|p;E=~(w|fo)&M
 return 1 if(f(f(w)&fo)|g(g(w)&fo)|h(h(k)&fo)|j(j(k)&fo))&E else 2 if(f(w)|g(w)|h(k)|j(k))&E else 0
def G(m,k,o,p,s,u):
 Z=[];us=m|k;Q=us|o|p
 if CK(m,k,o,p,s)==1:
  def W(q,mm,kk,oo,pp,g,ph,vc):
   f=0
   for d in DS[0 if g else 1+s]:
    md,ld=J[q][d]
    if md>=0 and(oo|pp)>>md&1 and not(mm|kk|oo|pp)>>ld&1:
     f=1;vk=3 if pp>>md&1 else 1;l=1<<ld;cr=ld//4==7-7*s;q1=1<<q;m1=1<<md;a,b,c,D=mm&~q1,kk&~q1,oo&~m1,pp&~m1
     if g or not cr:W(ld,a|l*(g<1),b|l*(g>0),c,D,g,ph+(ld,),vc+vk)
     else:Z.append((c,D,a,b|l,ph+(ld,),(-len(ph),-(vc+vk)),0))
   if not f and len(ph)>1:Z.append((oo,pp,mm,kk,ph,(-len(ph)+1,-vc),0))
  x=us
  while x:y=x&-x;q=y.bit_length()-1;x^=y;W(q,m,k,o,p,k&y,(q,),0)
  Z.sort(key=Y);return Z
 x=us
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y;g=k&y
  for d in DS[0 if g else 1+s]:
   ld=S[q][d]
   if ld>=0 and not Q>>ld&1:
    cr=ld//4==7-7*s;l=1<<ld;f=bool(g or cr)
    Z.append((o,p,m&~y|l*(1-f),k&~y|l*f,(q,ld),(not f,-(ld//4 if s==0 else 7-ld//4)),u+1))
 Z.sort(key=Y);return Z
def FT(m,k,o,u,v,dE,mE,E,rk,br,bg,pr):
 z=u(m|k);y=v(m|k)
 return BC(k&0x7E7E00)*3+BC(m&rk)*3+BC(m&(z|y))*4+BC(m&z&y)*5-BC(m&~dE)*7-BC(k&~mE)*8+BC((u(m&pr)|v(m&pr))&E)*10+(BC(m&br)*8+20*(m&bg==bg)if o else 0)
def EV(m,k,o,p,s):
 a,b,c,e=BC(m),BC(k),BC(o),BC(p);d=(a-c)*100+(b-e)*135;v=d+d*(24-a-b-c-e)//64
 E=~(m|k|o|p)&M;de=SW(E)|SE(E);ue=NW(E)|NE(E);me=ue|de
 if s:m,k,o,p=o,p,m,k
 sc=FT(m,k,o,NW,NE,de,me,E,0xFFFFF0,15,10,15<<24)-FT(o,p,m,SW,SE,ue,me,E,0xFFFFF00,15<<28,5<<28,240)
 return v+(sc if s==0 else-sc)
N=0;B=18000;T={};K=[[0,0]for _ in[0]*31];HT=[0]*1024
def AB(m,k,o,p,s,d,a,b,u):
 global N;N+=1
 if u>=40:return 0
 if N>B:return EV(m,k,o,p,s)
 z=m|k<<32|o<<64|p<<96|s<<128|u<<129;t=T.get(z)
 if t and t[0]>=d and(t[2]==0 or t[2]==1 and t[1]>=b or t[2]==2 and t[1]<=a):return t[1]
 if d<=0:
  h=CK(m,k,o,p,s)
  if h==0:return-9999-d
  if h==2:return EV(m,k,o,p,s)
 g=G(m,k,o,p,s,u)
 if not g:return-9999-d
 e=t[3]if t else 0;g.sort(key=lambda x:(x[4]!=e,x[4]not in K[d],-HT[x[4][0]<<5|x[4][-1]]))
 w=-99999;ao=a;bp=0;j=0
 for nm,nk,no,np,ph,ky,nu in g:
  v=-AB(nm,nk,no,np,1-s,d-(2 if j>2 and ky[0]>=0 and d>2 else 1),-b,-a,nu)
  if v>w:w=v;bp=ph
  if v>a:a=v
  if a>=b:
   if ky[0]>=0:K[d]=[ph,K[d][0]];HT[ph[0]<<5|ph[-1]]+=d*d
   break
  j+=1
 if N<=B and d>=T.get(z,(0,))[0]:T[z]=(d,w,(w>=b)+2*(w<=ao),bp)
 return w
def BM(t):
 m,k,o,p,s,u=P(t);g=G(m,k,o,p,s,u)if s==0 else G(o,p,m,k,s,u)
 if not g:return
 if not g[1:]:return g[0][4]
 global N,T,HT;N=0
 if len(T)>150000:T.clear()
 HT=[x>>1 for x in HT];bp=g[0][4]
 for d in range(1,31):
  a=bv=-20000;cp=0;bi=0
  for i,x in enumerate(g):
   v=-AB(*x[:4],1-s,d-1,-20000,-a,x[6])
   if v>bv:bv=v;cp=x[4];bi=i
   if v>a:a=v
  if N>B:break
  bp=cp;g.insert(0,g.pop(bi))
 return bp
def GO(t,L):
 p=BM(t);mv=p and''.join(NM[i]for i in p);return mv if mv in L else L[0]
def post(q,b):
 r=R.Request(U+q,json.dumps(b).encode(),{'content-type':'application/json'})
 try:
  with R.urlopen(r)as x:return json.load(x)
 except:sys.exit(1)
if __name__=='__main__':
 while 1:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':g=post('/move',{'game':g['game'],'move':GO(g['position'],g['legal_moves'])})
