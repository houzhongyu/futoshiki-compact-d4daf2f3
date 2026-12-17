from os import*
p=lambda x:getenv('MAKEFUN_'+x.upper()+'_DIR','/'+x)+'/'
i=p('input')
f,=listdir(i)
n,*a=open(i+f)
n=int(n)
r='123456789'[:n]
d={x+y:set(r if z=='0'else z)for x,b in zip(r,a)for y,z in zip(r,b.split())}
e=[]
for b in a[n+1:]:
 x,y,s,u,v=b.split()
 e.append([x+y,u+v][::61-ord(s)])
def F(d):
 t=[]
 for i in d:
  x,y=i
  c=d[i].copy()
  for j,v in d.items():
   if i!=j and(x==j[0]or y==j[1])and len(v)==1:c-=v
  for j,k in e:
   if i==j:c={z for z in c if z<max(d[k])}
   if i==k:c={z for z in c if z>min(d[j])}
  if not c:return
  d[i]=c
  if len(c)>1:t.append((len(c),i))
 if not t:
  print(*(min(v)for v in d.values()),file=open(p('output')+f[:-2]+'out','w'))
  quit()
 for z in sorted(d[i:=min(t)[1]]):F(d|{i:{z}})
F(d)
