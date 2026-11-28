/* lenscolg.c — collision search for lens spaces of ANY order q (all levels), deficit form.
   Classes G = (Z/q)^x/{±1} (size k), represented by u in [1, q/2] with gcd(u,q)=1.  Deficit a: G -> Z>=0, min a = 0,
   |a| = D (n = kR - D).  For each level e | q with e >= 3 and phi(e) > 2, the pushforward a_e on G_e and
   T_e(a)(t) = sum_{v in G_e} prod_{h in G_e} (t - c^{(e)}_{vh})^{a_e(h)},  c^{(e)}_h = w_e^h + w_e^{-h}.
   Lens spaces with deficits a, a' (same R) are isospectral iff T_e agree for all such e (Ikeda; level separation;
   levels with phi(e) <= 2 agree automatically).  Isometric iff a' = a o mu_u, u in G.
   Fingerprints: T_e(t_f) mod p_f, 3 primes p_f ≡ 1 mod q near 2^61.  usage: lenscolg q D                 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef __uint128_t u128;
static u64 mulm(u64 a,u64 b,u64 p){return (u64)((u128)a*b%p);}
static u64 powm(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=mulm(r,a,p);a=mulm(a,a,p);e>>=1;}return r;}
static int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int isprime64(u64 n){ if(n<2)return 0; for(u64 d=2;d<200;d++) if(n%d==0) return n==d;
  u64 d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  u64 B[]={2,3,5,7,11,13,17,19,23,29,31,37};
  for(int i=0;i<12;i++){u64 x=powm(B[i],d,n); if(x==1||x==n-1)continue; int ok=0;
    for(int r=1;r<s;r++){x=mulm(x,x,n); if(x==n-1){ok=1;break;}} if(!ok)return 0;} return 1;}
#define NF 3
#define MAXK 64
int q,k,D; int G[MAXK]; int idx[4096];        /* idx[u mod q] = class index */
int mul[MAXK][MAXK];                           /* mul[i][j] = index of G[i]*G[j] */
int nlev; int lev_e[32], lev_k[32]; int lev_map[32][MAXK]; /* class index -> level class index */
int lev_mul[32][MAXK][MAXK];
u64 P[NF]; u64 *tab[NF][32];                   /* tab[f][L][h*(D+1)+x] = (t - c_h)^x at level L */
typedef struct { u64 h[NF]; int id; } rec;
rec *R; long nrec=0, cap=0; int *store; long nstore=0, capstore=0;
int a[MAXK], b[MAXK];
static int canon_is_min(){ for(int u=1;u<k;u++){ for(int i=0;i<k;i++){ int x=a[mul[u][i]], y=a[i]; if(x<y) return 0; if(x>y) break; } } return 1; }
/* note: (a o mu_u)(i) = a[mul[u][i]] */
static void emit(){
  int hz=0; for(int i=0;i<k;i++) if(a[i]==0){hz=1;break;} if(!hz) return;
  if(!canon_is_min()) return;
  if(nrec==cap){cap=cap?2*cap:1<<16; R=realloc(R,cap*sizeof(rec));}
  if(nstore+k>capstore){capstore=capstore?2*capstore:1<<20; store=realloc(store,capstore*sizeof(int));}
  rec r; r.id=(int)(nstore/k); memcpy(store+nstore,a,k*sizeof(int)); nstore+=k;
  for(int f=0;f<NF;f++){ u64 p=P[f]; u64 acc=0;
    for(int L=0;L<nlev;L++){ int kk=lev_k[L]; int ae[MAXK]; memset(ae,0,sizeof(ae));
      for(int i=0;i<k;i++) ae[lev_map[L][i]]+=a[i];
      u64 tot=0, *T=tab[f][L];
      for(int v=0;v<kk;v++){ u64 pr=1; for(int h=0;h<kk;h++) if(ae[h]) pr=mulm(pr,T[lev_mul[L][v][h]*(D+1)+ae[h]],p); tot+=pr; if(tot>=p) tot-=p; }
      acc = (mulm(acc, 1000003ULL, p) + tot) % p; }   /* combine levels (equal T_e for all e => equal acc) */
    r.h[f]=acc; }
  R[nrec++]=r; }
static void gen(int i,int rem){ if(i==k-1){a[i]=rem; emit(); return;} for(int x=0;x<=rem;x++){a[i]=x; gen(i+1,rem-x);} }
static int cmp(const void*x,const void*y){const rec*A=x,*B=y; for(int f=0;f<NF;f++){if(A->h[f]<B->h[f])return -1; if(A->h[f]>B->h[f])return 1;} return 0;}
static int phi(int n){int c=0; for(int u=1;u<=n;u++) if(gcd(u,n)==1) c++; return c;}
int main(int argc,char**argv){
  q=atoi(argv[1]); D=atoi(argv[2]); k=0;
  for(int u=1;2*u<=q;u++) if(gcd(u,q)==1){ idx[u]=k; idx[q-u]=k; G[k++]=u; }
  for(int i=0;i<k;i++) for(int j=0;j<k;j++) mul[i][j]=idx[(G[i]*G[j])%q];
  nlev=0;
  for(int e=3;e<=q;e++) if(q%e==0 && phi(e)>2){ int L=nlev++; lev_e[L]=e; int kk=0; int eidx[4096]; int Ge[MAXK];
    for(int u=1;2*u<=e;u++) if(gcd(u,e)==1){ eidx[u]=kk; eidx[e-u]=kk; Ge[kk++]=u; }
    lev_k[L]=kk; for(int i=0;i<k;i++) lev_map[L][i]=eidx[G[i]%e];
    for(int v=0;v<kk;v++) for(int h=0;h<kk;h++) lev_mul[L][v][h]=eidx[(Ge[v]*Ge[h])%e];
    for(int f=0;f<NF;f++) tab[f][L]=(u64*)(long)Ge[0]; /* placeholder, filled below */
    /* stash Ge in lev_mul row k? store separately */
    for(int h=0;h<kk;h++) lev_map[L][MAXK-1-h]=Ge[h]; }
  u64 cand=(1ULL<<61)/q*q+1; int f=0;
  while(f<NF){ cand-=q; if(!isprime64(cand)) continue; u64 p=cand; u64 w=0;
    for(u64 x=2;;x++){ u64 y=powm(x,(p-1)/q,p); /* need primitive q-th root: check y^(q/l) != 1 for primes l|q */
      int ok=(y!=1); int qq=q; for(int l=2;l<=qq;l++) if(qq%l==0){ while(qq%l==0) qq/=l; if(powm(y,q/l,p)==1) ok=0; }
      if(ok){w=y;break;} }
    u64 t=(987654321ULL*(f+3)+12345)%p; P[f]=p;
    for(int L=0;L<nlev;L++){ int e=lev_e[L], kk=lev_k[L]; u64 we=powm(w,q/e,p); tab[f][L]=malloc(sizeof(u64)*kk*(D+1));
      for(int h=0;h<kk;h++){ int g=lev_map[L][MAXK-1-h]; u64 c=(powm(we,g,p)+powm(we,e-g,p))%p; u64 bb=(t+p-c)%p, v=1;
        for(int x=0;x<=D;x++){ tab[f][L][h*(D+1)+x]=v; v=mulm(v,bb,p);} } }
    f++; }
  if(k>MAXK/2){fprintf(stderr,"k too big\n");return 1;}
  gen(0,D);
  qsort(R,nrec,sizeof(rec),cmp);
  long ncol=0;
  for(long i=0;i+1<nrec;i++) if(cmp(&R[i],&R[i+1])==0){ ncol++;
      printf("COLL q=%d D=%d a=[",q,D); for(int j=0;j<k;j++) printf("%d%s",store[(long)R[i].id*k+j],j<k-1?",":"");
      printf("] a'=["); for(int j=0;j<k;j++) printf("%d%s",store[(long)R[i+1].id*k+j],j<k-1?",":""); printf("]\n"); }
  printf("SUMMARY q=%d k=%d D=%d Dmodk=%d levels=%d orbits=%ld collisions=%ld classes:",q,k,D,D%k,nlev,nrec,ncol);
  for(int j=0;j<k;j++) printf(" %d",G[j]); printf("\n");
  return 0; }
