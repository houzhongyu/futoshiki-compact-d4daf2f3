import os
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'
f,=os.listdir(i)
n,*a=open(i+f)
n=int(n)
e=[(int(x)*n+int(y)-n-1,int(u)*n+int(v)-n-1)[::61-ord(s)]for x,y,s,u,v in map(str.split,a[n+1:])]
def solve(b):
 for x,y in e:
  if b[x]>=b[y]>'0':return
 if '0'not in b:
  print(*b,file=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w'))
  quit()
 i=b.index('0')
 for c in '123456789'[:n]:
  if c not in b[i%n::n]+b[i-i%n:][:n]:
   solve(b.replace('0',c,1))
solve(''.join(a[:n])[::2])
