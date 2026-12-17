import os
p=lambda x:os.getenv('MAKEFUN_'+x.upper()+'_DIR','/'+x)+'/'
i=p('input')
f,=os.listdir(i)
n,*a=open(i+f)
n=int(n)
r='123456789'[:n]
def F(d):
 t=[]
 for i,c in d.items():
  for j,v in d.items():
   if i!=j and(i[0]==j[0]or i[1]==j[1])and len(v)<2:c=c.replace(v,'')
  for b in a[n+1:]:
   x,y,s,u,v=b.split()
   j,k=[x+y,u+v][::61-ord(s)]
   if i==j:c=''.join(z for z in c if z<d[k][-1])
   if i==k:c=''.join(z for z in c if z>d[j][0])
  if not c:return
  d[i]=c
  if len(c)>1:t.append((len(c),i))
 if not t:
  print(*d.values(),file=open(p('output')+f[:-2]+'out','w'))
  quit()
 for z in d[i:=min(t)[1]]:F(d|{i:z})
F({x+y:z.replace('0',r)for x,b in zip(r,a)for y,z in zip(r,b.split())})
