from bisect import*;import os
f=os.listdir('/input')[0];o=open('/output/'+f[:-2]+'out','w')
for s in[*open('/input/'+f)][2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=o)
