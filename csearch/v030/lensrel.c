/* lensrel.c — relative collisions over intermediate fields, prime q.
   G = (Z/q)^x/{±1} cyclic of order k (log index i <-> class g0^i), H = subgroup of order h | k (log shifts by k/h),
   K_H = fixed field of H.  T_H(a)(t) = sum_{s in H} prod_i (t - c_{i+s})^{a_i}  (relative trace K -> K_H).
   If T_H(a) = T_H(a') and f is H-invariant, then T(a+f) = T(a'+f) (absolute trace), so a relative collision of degree
   D0 yields isospectral lens pairs at every D = D0 + |f|, |f| in h*Z_{>=0}.
   Fingerprint: T_H(a)(t_f) mod p_f (2 primes < 2^31, p ≡ 1 mod q; ONE fixed embedding: T_H(a) lies in K_H[t], so
   equal relative traces give equal keys).  Enumerates ALL a with |a| = D0 (a canonical up to H-rotation), prints key
   collisions as candidate pairs "REL"; the pair is discarded if a' is a G-rotation of a (isometric).
   usage: lensrel q h D0                                                                                       */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
static u64 powm(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
static int isprime(u64 n){ if(n<2) return 0; for(u64 d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
#define MAXK 512
int q,k,h,D,step; int cls[MAXK]; u64 P[2]; u32 *B[2];
typedef struct { u64 key; long id; } rec_t;
rec_t *R; long nr=0,cap=0; unsigned char *store; long ns=0,scap=0;
int a[MAXK];
static int canonH(void){ for(int m=1;m<h;m++){ int s=m*step; for(int i=0;i<k;i++){int x=a[(i+s)%k],y=a[i]; if(x<y) return 0; if(x>y) break;} } return 1; }
static void leaf(void){
  if(!canonH()) return;
  u64 tot[2];
  for(int e=0;e<2;e++){ u64 p=P[e],t=0; for(int m=0;m<h;m++){ int s=m*step; u64 pr=1; for(int i=0;i<k;i++) if(a[i]) pr=pr*B[e][((i+s)%k)*(D+1)+a[i]]%p; t+=pr; } tot[e]=t%p; }
  if(nr==cap){cap=cap?2*cap:1<<16; R=realloc(R,cap*sizeof(rec_t));}
  if(ns+k>scap){scap=scap?2*scap:1<<20; store=realloc(store,scap);}
  for(int i=0;i<k;i++) store[ns+i]=(unsigned char)a[i];
  R[nr].key=(tot[0]<<31)|tot[1]; R[nr].id=ns; nr++; ns+=k;
}
static void gen(int i,int rem){ if(i==k-1){a[i]=rem; leaf(); return;} for(int x=0;x<=rem;x++){a[i]=x; gen(i+1,rem-x);} a[i]=0; }
static int cmp(const void*x,const void*y){u64 A=((rec_t*)x)->key,B2=((rec_t*)y)->key; return A<B2?-1:A>B2;}
static int grot(const unsigned char *u,const unsigned char *v){ for(int s=0;s<k;s++){ int ok=1; for(int i=0;i<k;i++) if(u[(i+s)%k]!=v[i]){ok=0;break;} if(ok) return s; } return -1; }
int main(int argc,char**argv){
  q=atoi(argv[1]); h=atoi(argv[2]); D=atoi(argv[3]); k=(q-1)/2; if(k%h){fprintf(stderr,"h must divide k\n");return 1;} step=k/h;
  int g0=2; for(;g0<q;g0++){int o=1,x=g0; while(x!=1){x=x*g0%q;o++;} if(o==q-1)break;}
  { int x=1; for(int i=0;i<k;i++){ cls[i]= x<=k? x : q-x; x=x*g0%q; } }
  u64 cand=(1ULL<<31)/q*q+1; int f=0; while(f<2){ cand-=q; if(isprime(cand)) P[f++]=cand; }
  for(f=0;f<2;f++){ u64 p=P[f],w=0; for(u64 x=2;;x++){u64 y=powm(x,(p-1)/q,p); if(y!=1){w=y;break;}}
    u64 t=(987654321ULL*(f+3)+12345)%p; B[f]=malloc(sizeof(u32)*k*(D+1));
    for(int j=0;j<k;j++){ u64 c=(powm(w,cls[j],p)+powm(w,q-cls[j],p))%p, b=(t+p-c)%p, v=1; for(int x=0;x<=D;x++){B[f][j*(D+1)+x]=(u32)v; v=v*b%p;} } }
  gen(0,D);
  qsort(R,nr,sizeof(rec_t),cmp);
  long nc=0, ng=0; /* ng: pairs a' = u a with u not in H (T_H(a) fixed by <H,u>); their lifts a+f, ua+f need not be isometric */
  for(long i=0;i<nr;){ long j=i; while(j+1<nr && R[j+1].key==R[i].key) j++;
    for(long x=i;x<=j;x++) for(long y=x+1;y<=j;y++){ unsigned char *u=store+R[x].id,*v=store+R[y].id;
        int gr=grot(u,v);
        if(gr>=0){ ng++; printf("RELG(rot %d) ",gr); } else nc++;
        printf("REL q=%d h=%d D0=%d a=[",q,h,D); for(int t=0;t<k;t++) printf("%d%s",u[t],t<k-1?",":"]");
        printf(" a'=["); for(int t=0;t<k;t++) printf("%d%s",v[t],t<k-1?",":"]\n"); }
    i=j+1; }
  printf("RSUMMARY q=%d k=%d h=%d D0=%d D0modh=%d vectors=%ld relpairs=%ld rotpairs=%ld\n",q,k,h,D,D%h,nr,nc,ng);
  return 0; }
