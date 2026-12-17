import os
p=lambda x:os.getenv('MAKEFUN_'+x.upper()+'_DIR','/'+x)+'/'
i=p('input')
f,=os.listdir(i)
n,*a=open(i+f)
r='123456789'[:int(n)]
e=[]
for b in a[int(n)+1:]:
 x,y,s,u,v=b.split()
 e+=[[x+y,u+v][::61-ord(s)]]
def F(d):
 t=10
 for i,c in d.items():
  for j,v in d.items():
   if i!=j and(i[0]==j[0]or i[1]==j[1])and len(v)<2:c=c.replace(v,'')
  for j,k in e:
   if i==j:c=''.join(z for z in c if z<d[k][-1])
   if i==k:c=''.join(z for z in c if z>d[j][0])
  if not c:return
  d[i]=c
  if 1<len(c)<t:t,h=len(c),i
 if t<10:
  for z in d[h]:F(d|{h:z})
 else:
  print(*d.values(),file=open(p('output')+f[:-2]+'out','w'))
  quit()
F({x+y:z.replace('0',r)for x,b in zip(r,a)for y,z in zip(r,b.split())})
