import sys,glob,os
from bisect import bisect_left as b
def f(s):
 t=list(map(int,s.split()));i=1;o=[]
 for _ in range(t[0]):
  n=t[i];a=t[i+1:i+1+n];i+=1+n;d=[]
  for x in a:
   j=b(d,x)
   if j==len(d):d+=[x]
   else:d[j]=x
  o+=[str(len(d))]
 return'\n'.join(o)
a=glob.glob('/input/*.in')
if a:
 os.makedirs('/output',exist_ok=1)
 for p in a:open('/output/'+p[7:-3]+'.out','w').write(f(open(p).read()))
else:print(f(sys.stdin.read()))
