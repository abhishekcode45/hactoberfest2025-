n = int(input())
num_0=0
ans = 0
while n>0:
    if n%10==9:
        num_0+=1
        n//=10
        continue
    ans = ans+(n%10+1)*(10**num_0)
    num_0+=1
    n//=10
print(ans)
