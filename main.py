import os
w, =os.listdir('/input')
b=open('/output/'+w[:-3]+'.out', 'w')
e=open('/input/'+w).read().split()[1:]
while e:
 t=int(e.pop(0));j=int(e.pop(0))+1;s='#'*j+'#'.join(map(e.pop, [0]*t))+'#'*j;a={s.find("S"):0};r=[*a]
 for i in r:
  for o in 1, j, -1, -j:
   n=i+o
   if n not in a and s[n]>'#':a[n]=a[i]+1;r+=n, 
 print(a.get(s.find("E"), -1), file=b)
