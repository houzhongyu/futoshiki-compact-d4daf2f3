import os
p=lambda x:os.getenv('MAKEFUN_'+x.upper()+'_DIR','/'+x)+'/'
i=p('input')
f,=os.listdir(i)
n,*a=open(i+f)
n=int(n)
j=lambda x,y:int(x)*n+int(y)-n-1
e=[(j(x,y),j(u,v))[::61-ord(s)]for x,y,s,u,v in map(str.split,a[n+1:])]
def F(b):
 if '0'not in b:
  print(*b,file=open(p('output')+f[:-2]+'out','w'))
  quit()
 i=b.index('0')
 for c in '123456789'[:n]:
  if c not in b[i%n::n]+b[i//n*n:][:n]:
   d=b.replace('0',c,1)
   if all(d[x]<d[y]or d[y]=='0'for x,y in e):F(d)
F(''.join(a[:n])[::2])
