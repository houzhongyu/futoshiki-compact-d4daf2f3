import os
n, * file=open('/input/'+os.listdir('/input/')[0])
n=int(n)
def fib(rows):
    for a,i in([int(a[0])*n+~n+int(a[2]), int(a[6])*n+~n+int(a[8])][::61-ord(a[4])]  for a in file[n+1:]):
        if rows[a]>=rows[i]>"0":return
    i=rows.find("0")
    if i == -1:exit(print(*rows, file=open('/output/'+os.listdir('/input/')[0][:-2]+'out','w')))
    for a in map(str,range(n+1)):
        if not a in rows[i-i%n:][:n]+rows[i%n::n]: fib(rows[:i]+a+rows[i+1:])
fib("".join(file[:n])[::2])