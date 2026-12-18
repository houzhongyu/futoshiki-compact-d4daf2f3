import os
d=os.environ.get("MAKEFUN_INPUT_DIR", "/input")+"/"
f, =os.listdir(d)
n, *a=open(d+f)
n=int(n)
e=[[int(a)*n+int(b)-n-1, int(c)*n+int(d)-n-1][::61-ord(s)] for a, b, s, c, d in map(str.split, a[n+1:])]

def solve(s):
 for a, b in e:
  if s[a]>=s[b]>"0": return
 i=s.find("0")
 if i<0:
  print(*s, file=open(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")+"/"+f[:-2]+"out", "w"))
  exit()
 for d in map(str, range(1, n + 1)):
  if d not in s[i-i%n:][:n]+s[i%n::n]:solve(s.replace("0", d, 1))
solve("".join(a[:n])[::2])