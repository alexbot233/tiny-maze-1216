import os
n=os.listdir('/input')[0];b=open('/input/'+n);next(b);o=''
for l in b:
 R=int(l.split()[0]);g=set();s=e=d=0
 for r in range(R):
  for c,v in enumerate(next(b).strip()):k=r+c*1j;v!='#'!=g.add(k);s+=k*(v>'R');e+=k*(v=='E')
 q={s}
 while q and{e}-q:q={x for p in q for x in(p+1,p-1,p+1j,p-1j)}&g;g-=q;d+=1
 o+=f"{(-1,d)[e in q]}\n"
open('/output/'+n[:-2]+'out','w').write(o)
