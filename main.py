import os
s=os.environ.get("MAKEFUN_INPUT_DIR", "/input")
k, = os.listdir(s)
n, *s = open(s+"/"+k)
n=int(n)
r=[[int(b)+int(a)*n-n-1, int(d)+int(c)*n-n-1][::61-ord(s)] for a, b, s, c, d in map(str.split, s[n+1:])]
digits="123456789"[:n]

def solve(s):
  for a, b in r:
    if s[a]>=s[b]>"0": return
  i=s.find("0")
  if i == -1:
    print(*s, file=open(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")+"/"+k[:-2]+"out", "w"))
    exit()
  used=s[i-i%n:][:n]+s[i%n::n]
  for d in digits:
    if d not in used:solve(s.replace("0", d, 1))
solve("".join(s[:n])[::2])
