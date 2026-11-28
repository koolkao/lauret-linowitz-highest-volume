# Checks that every q = 17 collision at D = 10, 14, 18, 22 (q17keys.txt, from lensfp) is a subfield lift (NOTE Prop 5.4):
# for some rotation u of a', with f = coset-wise common minimum (H = squares, h = 4, even log positions),
# T_H(a - f) = T_H(u a' - f) (fingerprints mod p at 3 random points). Output: q17_lifts.out
import re,collections,random
q=17;k=8;g0=3
cls=[];x=1
for i in range(k): cls.append(x if x<=k else q-x); x=x*g0%q
p=2147483249; assert (p-1)%q==0
w=next(pow(x,(p-1)//q,p) for x in range(2,100) if pow(x,(p-1)//q,p)!=1)
c=[(pow(w,g,p)+pow(w,q-g,p))%p for g in cls]
def TH(a,H,t):
    s=0
    for sh in H:
        pr=1
        for i in range(k):
            if a[i]: pr=pr*pow((t-c[(i+sh)%k])%p,a[i],p)%p
        s+=pr
    return s%p
H=[0,2,4,6]; random.seed(1); ts=[random.randrange(p) for _ in range(3)]
groups=collections.defaultdict(list)
for l in open('q17keys.txt'):
    m=re.match(r'KEY (\w+) q=17 D=(\d+) a=\[([\d,]+)\]',l); groups[(int(m[2]),m[1])].append(list(map(int,m[3].split(','))))
for (D,key),vs in sorted(groups.items()):
    a,b=vs[0],vs[1]; found=None
    for u in range(k):
        bu=[b[(i-u)%k] for i in range(k)]
        f=[min(min(a[j] for j in range(k) if j%2==i%2), min(bu[j] for j in range(k) if j%2==i%2)) for i in range(k)]
        a0=[x-y for x,y in zip(a,f)]; b0=[x-y for x,y in zip(bu,f)]
        if all(TH(a0,H,t)==TH(b0,H,t) for t in ts): found=(u,a0,b0,f); break
    print(D,a,b,'LIFT of degree',sum(found[1]),'rel. pair',found[1],found[2],'f =',found[3]) if found else print(D,a,b,'NOT a lift')
