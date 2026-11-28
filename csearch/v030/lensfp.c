/* lensfp.c — Lane A11: exact-scope collision + divisibility search for prime-order lens spaces, deficit form.
   T(a)(t) = sum_{s in Z/k} prod_{i} (t - c_{i+s})^{a_i},  index i <-> class g0^i mod q (log ordering, as lenscol.c),
   G = (Z/q)^x/{±1} cyclic of order k = (q-1)/2, c_g = w^g + w^{-g}.
   (A) Equal max multiplicity: L, L' isospectral <-> T(a) = T(a'), min a = min a' = 0, |a| = |a'| = D  (NOTE §1).
       Fingerprint: T(a)(t_f) mod p_f, two primes p_f < 2^31, p_f ≡ 1 mod q, random t_f -> 62-bit key.
       Equal polynomials give equal keys, so no collision is missed; key collisions are re-checked (exactly, or dismissed by fresh primes with keycheck.py).
   (B) Unequal max multiplicity: then T(a) = Psi^m T(b) with m >= 1 (Psi = minimal polynomial of c_1), so Psi | T(a),
       i.e. T(a)(c_1) = 0.  We test T(a)(c_1) mod p_f = 0 for both primes and print every such a ("ZERO").
       If none at degree D, no pair with unequal max multiplicities has its larger-max side at deficit degree D.
   Enumeration: canonical (lexicographically least rotation) vectors with a_0 = 0, prefix-pruned; OpenMP over
   prefixes (a_1, a_2).  Mode collect: re-enumerate and print vectors whose key is in the duplicate set.
   usage: lensfp q D [maxent|0] [npass pass]     (maxent: optional bound on entries, default D)                                */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32; typedef __uint128_t u128;
static u64 powm(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
static int isprime(u64 n){ if(n<2) return 0; for(u64 d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
#define MAXK 64
#define NE 4   /* evaluations: (p0,t0) (p1,t1) (p0,c1) (p1,c1) */
int q,k,D,MAXE; int cls[MAXK]; u64 P[2]; u32 *B[NE]; /* B[e][j*(D+1)+x] = (t_e - c_j)^x mod p */
static inline u32 Bv(int e,int j,int x){ return B[e][j*(MAXE+1)+x]; }
typedef struct { u64 *v; long n, cap; } vec;
static void push(vec *V,u64 x){ if(V->n==V->cap){V->cap=V->cap?2*V->cap:1<<20; V->v=realloc(V->v,V->cap*8);} V->v[V->n++]=x; }
static int cmpu(const void*x,const void*y){u64 a=*(u64*)x,b=*(u64*)y; return a<b?-1:a>b;}
u64 *dups=0; long ndups=0; int collect=0; int npass=1, pass=0; long nzero=0, norb=0;
static int canon_full(const int *a){ for(int s=1;s<k;s++) for(int i=0;i<k;i++){int x=a[(i+s)%k],y=a[i]; if(x<y) return 0; if(x>y) break;} return 1; }
typedef struct { int a[MAXK]; u32 pr[MAXK][NE][MAXK]; int tied[MAXK][MAXK]; int nt[MAXK]; vec out; long orb, zero; } st_t;
static void leaf(st_t *S){
  int *a=S->a;
  if(S->nt[k-1]>0 && !canon_full(a)) return;
  u64 tot[NE];
  for(int e=0;e<NE;e++){ u64 p=P[e&1], t=0; for(int s=0;s<k;s++) t+=S->pr[k-1][e][s]; tot[e]=t%p; }
  S->orb++;
  u64 key=(tot[0]<<31)|tot[1];
  if(tot[2]==0 && tot[3]==0){ S->zero++;
    #pragma omp critical
    { printf("ZERO q=%d D=%d a=[",q,D); for(int j=0;j<k;j++) printf("%d%s",a[j],j<k-1?",":"]\n"); fflush(stdout);} }
  if(npass>1 && (int)(((key*0x9E3779B97F4A7C15ULL)>>40)%npass)!=pass) return;
  if(!collect) push(&S->out,key);
  else { long lo=0,hi=ndups-1; while(lo<=hi){long m=(lo+hi)/2; if(dups[m]==key){
        #pragma omp critical
        { printf("KEY %016llx q=%d D=%d a=[",(unsigned long long)key,q,D); for(int j=0;j<k;j++) printf("%d%s",a[j],j<k-1?",":"]\n"); }
        break;} if(dups[m]<key) lo=m+1; else hi=m-1; } }
}
/* set position i to value x given state at i-1; returns 0 if pruned */
static int setpos(st_t *S,int i,int x){
  int *a=S->a; a[i]=x;
  int nt=0; int *T0=S->tied[i-1], *T1=S->tied[i];
  for(int u=0;u<S->nt[i-1];u++){ int r=T0[u]; int y=a[i-r]; if(x<y) return 0; if(x==y) T1[nt++]=r; }
  if(x==0) T1[nt++]=i;
  S->nt[i]=nt;
  for(int e=0;e<NE;e++){ u64 p=P[e&1]; u32 *src=S->pr[i-1][e], *dst=S->pr[i][e];
    if(x==0){ memcpy(dst,src,k*sizeof(u32)); continue; }
    for(int s=0;s<k;s++){ int j=i+s; if(j>=k) j-=k; dst[s]=(u32)((u64)src[s]*Bv(e,j,x)%p); } }
  return 1;
}
static void rec(st_t *S,int i,int rem){
  if(i==k-1){ if(rem>MAXE) return; if(setpos(S,i,rem)) leaf(S); return; }
  int lim=rem<MAXE?rem:MAXE;
  for(int x=0;x<=lim;x++){ if(setpos(S,i,x)) rec(S,i+1,rem-x); }
}
#define PL 7
static int (*task)[PL]; static int ntask=0, tcap=0;
static void gentask(int *pre,int i,int rem,int L){
  if(i==L){ if(ntask==tcap){tcap=tcap?2*tcap:1024; task=realloc(task,sizeof(int[PL])*tcap);} memcpy(task[ntask++],pre,sizeof(int)*PL); return; }
  for(int x=0;x<=rem && x<=MAXE;x++){ pre[i]=x; gentask(pre,i+1,rem-x,L); } }
static void run(void){
  int L = k-1 < PL ? k-1 : PL;   /* positions 1..L-1 fixed by the task; position 0 is 0 */
  int pre[PL]={0}; ntask=0; gentask(pre,1,D,L);
  vec all={0};
  #pragma omp parallel
  { st_t *S=calloc(1,sizeof(st_t));
    #pragma omp for schedule(dynamic,1)
    for(int t=0;t<ntask;t++){
      memset(S->a,0,sizeof(S->a)); S->nt[0]=0;
      for(int e=0;e<NE;e++) for(int s=0;s<k;s++) S->pr[0][e][s]=1;   /* a_0 = 0 */
      int ok=1, rem=D; for(int i=1;i<L;i++){ if(!setpos(S,i,task[t][i])){ok=0;break;} rem-=task[t][i]; }
      if(!ok) continue;
      if(L==k-1){ if(rem<=MAXE && setpos(S,k-1,rem)) leaf(S); continue; }
      rec(S,L,rem);
    }
    #pragma omp critical
    { for(long i=0;i<S->out.n;i++) push(&all,S->out.v[i]); norb+=S->orb; nzero+=S->zero; free(S->out.v); }
    free(S);
  }
  if(!collect){
    qsort(all.v,all.n,8,cmpu);
    for(long i=0;i+1<all.n;i++) if(all.v[i]==all.v[i+1]){ if(!ndups||dups[ndups-1]!=all.v[i]){dups=realloc(dups,(ndups+1)*8);dups[ndups++]=all.v[i];} }
    free(all.v);
  }
}
int main(int argc,char**argv){
  q=atoi(argv[1]); D=atoi(argv[2]); k=(q-1)/2; MAXE=argc>3?atoi(argv[3]):D; if(MAXE>D||MAXE<=0) MAXE=D; npass=argc>4?atoi(argv[4]):1; pass=argc>5?atoi(argv[5]):0;
  int g0=2; for(;g0<q;g0++){int o=1,x=g0; while(x!=1){x=x*g0%q;o++;} if(o==q-1)break;}
  { int x=1; for(int i=0;i<k;i++){ cls[i]= x<=k? x : q-x; x=x*g0%q; } }
  u64 cand=(1ULL<<31)/q*q+1; int f=0;
  while(f<2){ cand-=q; if(isprime(cand)) P[f++]=cand; }
  u64 c[2][MAXK], tr[2];
  for(f=0;f<2;f++){ u64 p=P[f],w=0; for(u64 x=2;;x++){u64 y=powm(x,(p-1)/q,p); if(y!=1){w=y;break;}}
    for(int j=0;j<k;j++) c[f][j]=(powm(w,cls[j],p)+powm(w,q-cls[j],p))%p;
    tr[f]=(987654321ULL*(f+3)+12345)%p; }
  for(int e=0;e<NE;e++){ int ff=e&1; u64 p=P[ff]; u64 t= e<2? tr[ff] : c[ff][0];
    B[e]=malloc(sizeof(u32)*k*(MAXE+1));
    for(int j=0;j<k;j++){ u64 b=(t+p-c[ff][j])%p, v=1; for(int x=0;x<=MAXE;x++){ B[e][j*(MAXE+1)+x]=(u32)v; v=v*b%p; } } }
  double t0=omp_get_wtime();
  run();
  long orb=norb;
  printf("PASS1 npass=%d pass=%d q=%d k=%d D=%d Dmodk=%d maxent=%d orbits=%ld keydups=%ld zeros=%ld time=%.1fs p=%llu,%llu\n",npass,pass,q,k,D,D%k,MAXE,orb,ndups,nzero,omp_get_wtime()-t0,
         (unsigned long long)P[0],(unsigned long long)P[1]);
  fflush(stdout);
  if(ndups){ collect=1; norb=0; nzero=0; run(); }
  printf("DONE q=%d D=%d classes(log order):",q,D); for(int j=0;j<k;j++) printf(" %d",cls[j]); printf("\n");
  return 0;
}
