from itertools import combinations
N=[sum(1<<(i^(1<<j)) for j in range(6)) for i in range(64)]
def solve(x,trace=False):
    white=((1<<64)-1)^x;steps=0
    while white:
        targets=0;t=x
        while t:
            b=t&-t;t-=b;q=N[b.bit_length()-1]&white
            if not q&(q-1):targets|=q
        if not targets:return -1
        x|=targets;white^=targets;steps+=1
        if trace:print(steps,[v for v in range(64) if targets>>v&1])
    return steps
x=0x4c662ce8a9ad07dd
assert x.bit_count()==32 and solve(x,True)==17
print('one exchange maximum',max(solve(x^1<<i^1<<j) for i in range(64) if x>>i&1 for j in range(64) if not x>>j&1))
