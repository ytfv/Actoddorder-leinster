#include <bits/stdc++.h>
using namespace std;
struct FF {
 int d,q,ord,g; vector<int> logt,expt; vector<uint16_t> at,st; int p2=361;
 int addraw(int a,int b){int z=0,p=1;for(int i=0;i<d;i++){int v=a%19+b%19;if(v>=19)v-=19;z+=v*p;p*=19;a/=19;b/=19;}return z;}
 int rawmul(int a,int b){int A[4]={},B[4]={},C[7]={};for(int i=0;i<d;i++){A[i]=a%19;a/=19;B[i]=b%19;b/=19;}for(int i=0;i<d;i++)for(int j=0;j<d;j++)C[i+j]+=A[i]*B[j];for(int i=2*d-2;i>=d;i--){int c=C[i]%19;if(d==3)C[i-3]+=2*c;else{C[i-4]-=8*c;C[i-3]-=c;}}int z=0,p=1;for(int i=0;i<d;i++){z+=((C[i]%19+19)%19)*p;p*=19;}return z;}
 int rawpow(int a,int x){int z=1;for(;x;x>>=1,a=rawmul(a,a))if(x&1)z=rawmul(z,a);return z;}
 FF(int D):d(D){q=1;for(int i=0;i<d;i++)q*=19;ord=q-1; vector<int> primes;int r=ord;for(int i=2;i*i<=r;i++)if(r%i==0){primes.push_back(i);while(r%i==0)r/=i;}if(r>1)primes.push_back(r);for(g=2;g<q;g++){bool ok=true;for(int l:primes)if(rawpow(g,ord/l)==1){ok=false;break;}if(ok)break;}logt.assign(q,-1);expt.resize(2*ord+1);int a=1;for(int i=0;i<ord;i++){if(logt[a]!=-1)throw runtime_error("field cycle early");logt[a]=i;expt[i]=expt[i+ord]=a;a=rawmul(a,g);}if(a!=1)throw runtime_error("field failed");expt[2*ord]=1;at.resize(p2*p2);st.resize(p2*p2);for(int x=0;x<p2;x++)for(int y=0;y<p2;y++){at[x*p2+y]=(x%19+y%19)%19+19*((x/19+y/19)%19);st[x*p2+y]=(x%19-y%19+19)%19+19*((x/19-y/19+19)%19);} }
 inline int add(int a,int b)const{return at[(a%361)*361+b%361]+361*at[(a/361)*361+b/361];}
 inline int sub(int a,int b)const{return st[(a%361)*361+b%361]+361*st[(a/361)*361+b/361];}
 inline int neg(int a)const{return sub(0,a);}
 inline int mul(int a,int b)const{return (a&&b)?expt[logt[a]+logt[b]]:0;}
 inline int inv(int a)const{if(!a)throw runtime_error("inverse zero");return expt[ord-logt[a]];}
 inline int pow(int a,long long k)const{if(!k)return 1;if(!a)return 0;return expt[(k*logt[a])%ord];}
};
void trim(vector<int>&a){while(!a.empty()&&!a.back())a.pop_back();}
vector<int> rem(vector<int>a,const vector<int>&b,const FF&f){int n=(int)b.size()-1,ib=f.inv(b.back());while((int)a.size()>n){int k=(int)a.size()-1-n,t=f.mul(a.back(),ib);if(t)for(int j=0;j<n;j++)a[k+j]=f.sub(a[k+j],f.mul(t,b[j]));a.pop_back();trim(a);}return a;}
int result(vector<int>a,vector<int>b,const FF&f){if(a.empty()||b.empty())return 0;int z=1;while(true){int m=(int)a.size()-1,n=(int)b.size()-1;if(n==0)return f.mul(z,f.pow(b[0],m));if(m==0)return f.mul(z,f.pow(a[0],n));if(m<n){if((m*n)&1)z=f.neg(z);swap(a,b);continue;}auto r=rem(a,b,f);if(r.empty())return 0;if((m*n)&1)z=f.neg(z);z=f.mul(z,f.pow(b.back(),m-(int)r.size()+1));a=move(b);b=move(r);}}
int nominal(vector<int>a,vector<int>b,int m,int n,const FF&f){trim(a);trim(b);if(a.empty()||b.empty())return 0;int d=(int)a.size()-1,e=(int)b.size()-1;if(d<m&&e<n)return 0;int z=result(a,b,f);if(d<m){z=f.mul(z,f.pow(b.back(),m-d));if(((m-d)*n)&1)z=f.neg(z);}if(e<n)z=f.mul(z,f.pow(a.back(),n-e));return z;}

struct Dual{int v,a,b;};
Dual da(Dual x,Dual y,const FF&f){return{f.add(x.v,y.v),f.add(x.a,y.a),f.add(x.b,y.b)};}
Dual ds(Dual x,Dual y,const FF&f){return{f.sub(x.v,y.v),f.sub(x.a,y.a),f.sub(x.b,y.b)};}
Dual dm(Dual x,Dual y,const FF&f){return{f.mul(x.v,y.v),f.add(f.mul(x.a,y.v),f.mul(x.v,y.a)),f.add(f.mul(x.b,y.v),f.mul(x.v,y.b))};}
Dual dn(Dual x,const FF&f){return{f.neg(x.v),f.neg(x.a),f.neg(x.b)};}
Dual di(Dual x,const FF&f){int inv=f.inv(x.v),r=f.neg(f.mul(inv,inv));return{inv,f.mul(r,x.a),f.mul(r,x.b)};}
Dual dp(Dual x,int k,const FF&f){if(k==0)return{1,0,0};int v=f.pow(x.v,k),d=f.mul(k%19,f.pow(x.v,k-1));return{v,f.mul(d,x.a),f.mul(d,x.b)};}
bool dz(Dual x){return !x.v&&!x.a&&!x.b;}
void dt(vector<Dual>&a){while(!a.empty()&&dz(a.back()))a.pop_back();}
bool drem(vector<Dual>&a,const vector<Dual>&b,const FF&f){if(!b.back().v)return false;int n=b.size()-1;Dual ib=di(b.back(),f);while((int)a.size()>n){int k=(int)a.size()-1-n;Dual t=dm(a.back(),ib,f);if(!dz(t))for(int j=0;j<n;j++)a[k+j]=ds(a[k+j],dm(t,b[j],f),f);a.pop_back();dt(a);}return true;}
bool dres(vector<Dual>a,vector<Dual>b,const FF&f,Dual&out){Dual z{1,0,0};if(a.empty()||b.empty()){out={0,0,0};return true;}while(true){int m=a.size()-1,n=b.size()-1;if(n==0){out=dm(z,dp(b[0],m,f),f);return true;}if(m==0){out=dm(z,dp(a[0],n,f),f);return true;}if(m<n){if(m*n&1)z=dn(z,f);swap(a,b);continue;}if(!drem(a,b,f))return false;if(a.empty()){out={0,0,0};return true;}if(m*n&1)z=dn(z,f);z=dm(z,dp(b.back(),m-(int)a.size()+1,f),f);swap(a,b);}}
// DFT using smallest prime factor. Root w has exact order n.
vector<int> fft(const vector<int>&x,int w,const FF&f){int n=x.size();if(n<=1)return x;int r=2;while(r*r<=n&&n%r)r++;if(n%r)r=n;int m=n/r;if(m==1){vector<int> z(n),p(n);p[0]=1;for(int i=1;i<n;i++)p[i]=f.mul(p[i-1],w);for(int k=0;k<n;k++){int a=0,idx=0;for(int j=0;j<n;j++){a=f.add(a,f.mul(x[j],p[idx]));idx+=k;if(idx>=n)idx-=n;}z[k]=a;}return z;}vector<vector<int>> y(r);int wi=f.pow(w,r),wr=f.pow(w,m);for(int i=0;i<r;i++){vector<int> v(m);for(int j=0;j<m;j++)v[j]=x[i+r*j];y[i]=fft(v,wi,f);}vector<int> z(n);int w1=1;vector<int> v(r);for(int k=0;k<m;k++,w1=f.mul(w1,w)){int t=1;for(int j=0;j<r;j++,t=f.mul(t,w1))v[j]=f.mul(y[j][k],t);auto z1=fft(v,wr,f);for(int j=0;j<r;j++)z[k+m*j]=z1[j];}return z;}
struct Poly{int dx,dy;vector<vector<int>> c;};
Poly readpoly(){Poly p;int nz;if(!(cin>>p.dx>>p.dy>>nz))throw runtime_error("input");p.c.assign(p.dy+1,vector<int>(p.dx+1));for(int k=0;k<nz;k++){int x,y,c;cin>>x>>y>>c;p.c[y][x]=(c%19+19)%19;}return p;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);Poly A=readpoly(),B=readpoly();int D=A.dx*B.dy+B.dx*A.dy; // degree upper bound
 int dim=3,N=0;for(;dim<=4;dim++){int q=1;for(int j=0;j<dim;j++)q*=19;for(int n=D+1;n<q;n++)if((q-1)%n==0){N=n;break;}if(N)break;}if(!N)throw runtime_error("degree bound exceeds available extension");FF f(dim);int w=f.pow(f.g,f.ord/N);cerr<<"bound="<<D<<" N="<<N<<" dim="<<dim<<" g="<<f.g<<"\n";vector<vector<int>> av(A.dy+1),bv(B.dy+1);
#pragma omp parallel for schedule(dynamic)
for(int j=0;j<=A.dy;j++){A.c[j].resize(N);av[j]=fft(A.c[j],w,f);if(j%16==0)cerr<<"A eval "<<j<<"\n";}
#pragma omp parallel for schedule(dynamic)
for(int j=0;j<=B.dy;j++){B.c[j].resize(N);bv[j]=fft(B.c[j],w,f);if(j%16==0)cerr<<"B eval "<<j<<"\n";}
vector<int> c0(N),c1(N),bad(N);
#pragma omp parallel for schedule(dynamic,64)
for(int k=0;k<N;k++){
 vector<Dual>a(A.dy+1),b(B.dy+1);for(int j=0;j<=A.dy;j++)a[j]={av[j][k],j==0,j==1};for(int j=0;j<=B.dy;j++)b[j]={bv[j][k],0,0};
 Dual out; if(!a.back().v||!b.back().v||!dres(move(a),move(b),f,out)){bad[k]=1;}else{c0[k]=out.a;c1[k]=out.b;}
 if(k%4096==0)cerr<<"Dual eval "<<k<<"\n";
}
vector<int> ep{1},roots;for(int k=0;k<N;k++)if(bad[k]){int x=f.pow(w,k);roots.push_back(x);vector<int> next(ep.size()+1);for(int i=0;i<(int)ep.size();i++){next[i]=f.sub(next[i],f.mul(x,ep[i]));next[i+1]=f.add(next[i+1],ep[i]);}ep.swap(next);}
cerr<<"Erasures "<<roots.size()<<"\n";if(D+(int)roots.size()>=N)throw runtime_error("too many erasures");vector<int> epad=ep;epad.resize(N);auto eval=fft(epad,w,f);
for(int k=0;k<N;k++){c0[k]=f.mul(c0[k],eval[k]);c1[k]=f.mul(c1[k],eval[k]);}
int ik=f.inv(N%19);
for(auto &c:{ref(c0),ref(c1)}){auto r=fft(c.get(),f.inv(w),f);for(int i=0;i<N;i++){r[i]=f.mul(r[i],ik);if(i>D+(int)roots.size()&&r[i])throw runtime_error("degree bound failure");}trim(r);vector<int> q(r.size()-ep.size()+1);int d=ep.size()-1;while((int)r.size()>d){int k=r.size()-1-d,t=r.back();q[k]=t;if(t)for(int j=0;j<d;j++)r[k+j]=f.sub(r[k+j],f.mul(t,ep[j]));r.pop_back();trim(r);}if(!r.empty())throw runtime_error("erasure division failure");trim(q);cout<<q.size()<<"\n";for(int x:q){if(x>=19)throw runtime_error("nonbase interpolant");cout<<x<<' ';}cout<<"\n";}}
