import os
from bisect import*
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(d)[0];a=list(map(int,open(d+'/'+n).read().split()));i=1;out=[]
for _ in range(a[0]):
 N=a[i];i+=1;t=[]
 for x in a[i:i+N]:j=bisect_left(t,x);t[j:j+1]=[x]
 i+=N;out.append(str(len(t)))
open(o+'/'+n[:-3]+'.out','w').write('\n'.join(out))
