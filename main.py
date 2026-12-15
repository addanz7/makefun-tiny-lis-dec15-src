from os import listdir
from bisect import*
n=listdir('/input')[0]
i=map(int,open('/input/'+n).read().split())
r=[]
for _ in range(next(i)):
 t=[]
 for _ in range(next(i)):
  x=next(i);j=bisect_left(t,x);t[j:j+1]=[x]
 r+=len(t),
print(*r,sep='\n',file=open('/output/'+n[:-2]+'out','w'))
