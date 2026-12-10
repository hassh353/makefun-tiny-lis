from bisect import*
import sys
d=iter(map(int,sys.stdin.read().split()));o=[]
for _ in[0]*next(d):
 b=[]
 for _ in[0]*next(d):
  x=next(d);j=bisect_left(b,x);b[j:j+1]=[x]
 o+=str(len(b)),
print(*o,sep='\n')
