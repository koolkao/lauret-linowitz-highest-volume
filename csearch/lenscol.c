/* lenscol.c — collision search for the deficit-form lens invariant T(a), prime q.
   T(a)(t) = sum_{s in G} prod_{g in G} (t - c_{sg})^{a_g},  G = (Z/q)^x/{±1} cyclic of order k=(q-1)/2,
   c_g = w^g + w^{-g}.  Isospectral lens pairs of order q at n = kR - D  <->  T(a) = T(a') with min a = min a' = 0,
   |a| = |a'| = D, a' not a rotation of a (NOTE §1, (1.1)).
   Fingerprint: T(a)(t_j) mod p_j for 3 (prime, point) pairs, p_j ≡ 1 mod q; w = primitive q-th root mod p_j.
   Candidate collisions (equal fingerprints, different rotation classes) are printed for exact re-check
   (exact.py / verify.py).  A missed collision is impossible: equal polynomials give equal fingerprints.
   usage: lenscol q D            (all a with |a|=D, min a = 0)                                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64; typedef __uint128_t u128;
static u64 mulm(u64 a,u64 b,u64 p){return (u64)((u128)a*b%p);}
static u64 powm(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=mulm(r,a,p);a=mulm(a,a,p);e>>=1;}return r;}
static int isprime64(u64 n){ if(n<2)return 0; for(u64 d=2;d*d<=n && d<1000000;d++) if(n%d==0) return n==d; 
  /* Miller-Rabin deterministic bases for 64-bit */
  u64 d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  u64 B[]={2,3,5,7,11,13,17,19,23,29,31,37};
  for(int i=0;i<12;i++){u64 a=B[i]%n; if(!a)continue; u64 x=powm(a,d,n); if(x==1||x==n-1)continue; int ok=0;
    for(int r=1;r<s;r++){x=mulm(x,x,n); if(x==n-1){ok=1;break;}} if(!ok)return 0;} return 1;}
#define NF 3
int q,k,D; int cls[64]; /* cls[i] = g0^i mod q reduced to [1,k] */
u64 P[NF], *tab[NF]; /* tab[f][(i*k + s)*(D+1)+e] not needed; use tab[f][j*(D+1)+e] = (t - c_{class j})^e, j index by log */
int *rot; /* rot[s*k+i] = log-index of class g0^{i+s} = (i+s)%k */
typedef struct { u64 h[NF]; int id; } rec;
rec *R; long nrec=0, cap=0; int *store; long nstore=0, capstore=0; /* canonical vectors */
int a[64];
static int canon_is_min(){ /* is a lexicographically minimal among its k rotations? */
  for(int s=1;s<k;s++){ for(int i=0;i<k;i++){int x=a[(i+s)%k],y=a[i]; if(x<y) return 0; if(x>y) break; if(i==k-1) {} } }
  return 1; }
static void emit(){
  if(!canon_is_min()) return;
  int hz=0; for(int i=0;i<k;i++) if(a[i]==0){hz=1;break;} if(!hz) return;
  if(nrec==cap){cap=cap?2*cap:1<<16; R=realloc(R,cap*sizeof(rec));}
  if(nstore+k>capstore){capstore=capstore?2*capstore:1<<20; store=realloc(store,capstore*sizeof(int));}
  rec r; r.id=(int)(nstore/k);
  memcpy(store+nstore,a,k*sizeof(int)); nstore+=k;
  for(int f=0;f<NF;f++){ u64 p=P[f], tot=0; u64 *T=tab[f];
    for(int s=0;s<k;s++){ u64 pr=1; for(int i=0;i<k;i++) if(a[i]) pr=mulm(pr,T[((i+s)%k)*(D+1)+a[i]],p); tot+=pr; if(tot>=p) tot-=p; }
    r.h[f]=tot; }
  R[nrec++]=r; }
static void gen(int i,int rem){ if(i==k-1){a[i]=rem; emit(); return;} for(int x=0;x<=rem;x++){a[i]=x; gen(i+1,rem-x);} }
static int cmp(const void*x,const void*y){const rec*A=x,*B=y; for(int f=0;f<NF;f++){if(A->h[f]<B->h[f])return -1; if(A->h[f]>B->h[f])return 1;} return 0;}
int main(int argc,char**argv){
  q=atoi(argv[1]); D=atoi(argv[2]); k=(q-1)/2;
  int g0=2; for(;g0<q;g0++){int o=1,x=g0; while(x!=1){x=x*g0%q;o++;} if(o==q-1)break;}
  { int x=1; for(int i=0;i<k;i++){ cls[i]= x<=k? x : q-x; x=x*g0%q; } }
  u64 base=(1ULL<<61)/q*q+1; int f=0; u64 cand=base; u64 tseed=1234567;
  while(f<NF){ cand-= q; if(!isprime64(cand)) continue; u64 p=cand;
    u64 w=0; for(u64 x=2;;x++){ u64 y=powm(x,(p-1)/q,p); if(y!=1){w=y;break;} }
    u64 t=(tseed*(f+7)*1000003ULL)%p;
    P[f]=p; tab[f]=malloc(sizeof(u64)*k*(D+1));
    for(int j=0;j<k;j++){ int g=cls[j]; u64 c=(powm(w,g,p)+powm(w,q-g,p))%p; u64 b=(t+p-c)%p; u64 v=1;
      for(int e=0;e<=D;e++){ tab[f][j*(D+1)+e]=v; v=mulm(v,b,p);} }
    f++; }
  gen(0,D);
  qsort(R,nrec,sizeof(rec),cmp);
  long ncol=0;
  for(long i=0;i+1<nrec;i++){ if(cmp(&R[i],&R[i+1])==0){ ncol++;
      printf("COLL q=%d D=%d  a=[",q,D); for(int j=0;j<k;j++) printf("%d%s",store[(long)R[i].id*k+j],j<k-1?",":"");
      printf("]  a'=["); for(int j=0;j<k;j++) printf("%d%s",store[(long)R[i+1].id*k+j],j<k-1?",":""); printf("]\n"); } }
  printf("SUMMARY q=%d k=%d D=%d Dmodk=%d classes=%ld collisions=%ld  (index j <-> class %d^j mod q:",q,k,D,D%k,nrec,ncol,g0);
  for(int j=0;j<k;j++) printf(" %d",cls[j]); printf(")\n");
  return 0; }
