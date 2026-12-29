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
// DFT using smallest prime factor. Root w has exact order n.
vector<int> fft(const vector<int>&x,int w,const FF&f){int n=x.size();if(n<=1)return x;int r=2;while(r*r<=n&&n%r)r++;if(n%r)r=n;int m=n/r;if(m==1){vector<int> z(n),p(n);p[0]=1;for(int i=1;i<n;i++)p[i]=f.mul(p[i-1],w);for(int k=0;k<n;k++){int a=0,idx=0;for(int j=0;j<n;j++){a=f.add(a,f.mul(x[j],p[idx]));idx+=k;if(idx>=n)idx-=n;}z[k]=a;}return z;}vector<vector<int>> y(r);int wi=f.pow(w,r),wr=f.pow(w,m);for(int i=0;i<r;i++){vector<int> v(m);for(int j=0;j<m;j++)v[j]=x[i+r*j];y[i]=fft(v,wi,f);}vector<int> z(n);int w1=1;vector<int> v(r);for(int k=0;k<m;k++,w1=f.mul(w1,w)){int t=1;for(int j=0;j<r;j++,t=f.mul(t,w1))v[j]=f.mul(y[j][k],t);auto z1=fft(v,wr,f);for(int j=0;j<r;j++)z[k+m*j]=z1[j];}return z;}
struct Poly{int dx,dy;vector<vector<int>> c;};
Poly readpoly(){Poly p;int nz;if(!(cin>>p.dx>>p.dy>>nz))throw runtime_error("input");p.c.assign(p.dy+1,vector<int>(p.dx+1));for(int k=0;k<nz;k++){int x,y,c;cin>>x>>y>>c;p.c[y][x]=(c%19+19)%19;}return p;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);Poly A=readpoly(),B=readpoly();int D=A.dx*B.dy+B.dx*A.dy; // degree upper bound
 int dim=3,N=0;for(;dim<=4;dim++){int q=1;for(int j=0;j<dim;j++)q*=19;for(int n=D+1;n<q;n++)if((q-1)%n==0){N=n;break;}if(N)break;}if(!N)throw runtime_error("degree bound exceeds available extension");FF f(dim);int w=f.pow(f.g,f.ord/N);cerr<<"bound="<<D<<" N="<<N<<" dim="<<dim<<" g="<<f.g<<"\n";vector<vector<int>> av(A.dy+1),bv(B.dy+1);
#pragma omp parallel for schedule(dynamic)
for(int j=0;j<=A.dy;j++){A.c[j].resize(N);av[j]=fft(A.c[j],w,f);if(j%16==0)cerr<<"A eval "<<j<<"\n";}
#pragma omp parallel for schedule(dynamic)
for(int j=0;j<=B.dy;j++){B.c[j].resize(N);bv[j]=fft(B.c[j],w,f);if(j%16==0)cerr<<"B eval "<<j<<"\n";}vector<int> c(N);
#pragma omp parallel for schedule(dynamic,64)
for(int k=0;k<N;k++){vector<int>a(A.dy+1),b(B.dy+1);for(int j=0;j<=A.dy;j++)a[j]=av[j][k];for(int j=0;j<=B.dy;j++)b[j]=bv[j][k];c[k]=nominal(move(a),move(b),A.dy,B.dy,f);if(k%4096==0)cerr<<"Res eval "<<k<<"\n";}auto r=fft(c,f.inv(w),f);int ik=f.inv(N%19);for(int i=0;i<N;i++){r[i]=f.mul(r[i],ik);if(r[i]>=19)throw runtime_error("nonbase interpolant at "+to_string(i));if(i>D&&r[i]!=0)throw runtime_error("degree bound failure");}trim(r);cout<<r.size()<<"\n";for(int x:r)cout<<x<<' ';cout<<"\n";}
