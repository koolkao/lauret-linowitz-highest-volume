# keycheck.py — re-test lensfp key collisions ("KEY" lines) with 3 fresh primes p ≡ 1 (mod q) near 2^40 at random points.
# A genuine collision T(a) = T(a') (any pair in a key group) passes every test; a 62-bit key accident fails (then no exact check is needed).
# usage: python3 keycheck.py q keyfile
import re,random,collections,sys,math
q=int(sys.argv[1]); k=(q-1)//2
def isp(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
pf=[p for p in range(2,q) if isp(p) and (q-1)%p==0]
g0=next(g for g in range(2,q) if all(pow(g,(q-1)//p,q)!=1 for p in pf))
cls=[];x=1
for i in range(k): cls.append(x if x<=k else q-x); x=x*g0%q
ps=[]; c=(1<<40)//q*q+1
while len(ps)<3:
    c-=q
    if isp(c): ps.append(c)
random.seed(2026)
G=collections.defaultdict(list)
for l in open(sys.argv[2]):
    m=re.match(r'KEY (\w+) q=(\d+) D=(\d+) a=\[([\d,]+)\]',l)
    if m and int(m[2])==q: G[m[1]].append(list(map(int,m[4].split(','))))
for key,vs in G.items():
    res=[]
    for p in ps:
        w=next(pow(x,(p-1)//q,p) for x in range(2,500) if pow(x,(p-1)//q,p)!=1)
        cc=[(pow(w,g,p)+pow(w,q-g,p))%p for g in cls]; t=random.randrange(p)
        T=lambda a: sum(math.prod(pow(t-cc[(i+s)%k],a[i],p) for i in range(k))%p for s in range(k))%p
        vals=[T(v) for v in vs]; res.append(any(vals[i]==vals[j] for i in range(len(vs)) for j in range(i+1,len(vs))))
    print(key, vs, "GENUINE-CANDIDATE (check exactly)" if all(res) else "key accident (fails fresh primes)", res)
