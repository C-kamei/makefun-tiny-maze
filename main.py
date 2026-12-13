import os,glob
D=os.environ
i=glob.glob(D.get('MAKEFUN_INPUT_DIR','/input')+'/*')[0]
L=open(i).read().splitlines()
p=0
T=int(L[p]);p+=1
R=[]
for _ in range(T):
 r,c=map(int,L[p].split());p+=1
 g=''.join(L[p:p+r]);p+=r
 s=g.find('S');e=g.find('E');q=[s];v={s:0};k=0
 while k<len(q):
  x=q[k];k+=1
  if x==e:break
  for y in (x-1,x+1,x-c,x+c):
   if 0<=y<len(g)and y not in v and g[y]!='#'and(x%c or c<2 or y!=x-1)and(x%c<c-1 or c<2 or y!=x+1):
    v[y]=v[x]+1;q.append(y)
 R.append(str(v.get(e,-1)))
open(D.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+os.path.basename(i)[:-2]+'out','w').write('\n'.join(R)+'\n')
