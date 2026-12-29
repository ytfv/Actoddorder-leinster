#include <bits/stdc++.h>
#include <gmp.h>
using namespace std;using P=vector<uint32_t>;
int mt[19][19],st[19][19],at[19][19],iv[19];
void init(){for(int a=0;a<19;a++)for(int b=0;b<19;b++){mt[a][b]=a*b%19;st[a][b]=(a-b+19)%19;at[a][b]=(a+b)%19;if(a*b%19==1)iv[a]=b;}}void trim(P&a){while(!a.empty()&&!a.back())a.pop_back();}int deg(const P&a){return (int)a.size()-1;}
P sub(P a,const P&b){a.resize(max(a.size(),b.size()));for(size_t i=0;i<b.size();i++)a[i]=st[a[i]][b[i]];trim(a);return a;}
P add(P a,const P&b){a.resize(max(a.size(),b.size()));for(size_t i=0;i<b.size();i++)a[i]=at[a[i]][b[i]];trim(a);return a;}
P mul(const P&a,const P&b,int lim=INT_MAX){if(a.empty()||b.empty()||lim<=0)return {};int n=min((int)(a.size()+b.size()-1),lim);P c(n);if(min(a.size(),b.size())<32){for(int i=0;i<(int)a.size()&&i<n;i++)if(a[i])for(int j=0;j<(int)b.size()&&i+j<n;j++)c[i+j]=at[c[i+j]][mt[a[i]][b[j]]];}else{if((uint64_t)min(a.size(),b.size())*324>=4294967296ULL)throw runtime_error("packed overlap exceeds radix");mpz_t A,B,C;mpz_inits(A,B,C,nullptr);mpz_import(A,a.size(),-1,4,0,0,a.data());mpz_import(B,b.size(),-1,4,0,0,b.data());mpz_mul(C,A,B);P raw(a.size()+b.size());size_t nn=0;mpz_export(raw.data(),&nn,-1,4,0,0,C);for(int k=0;k<n;k++)c[k]=raw[k]%19;mpz_clears(A,B,C,nullptr);}trim(c);return c;}
P monic(P a){trim(a);if(a.empty())return a;int t=iv[a.back()];if(t!=1)for(auto&v:a)v=mt[v][t];return a;}
P revpad(P a,int n){a.resize(n);reverse(a.begin(),a.end());trim(a);return a;}
P invseries(P a,int n){if(a.empty()||!a[0])throw runtime_error("series inverse");P g{(uint32_t)iv[a[0]]};for(int k=1;k<n;){k=min(k*2,n);P t=mul(a,g,k);t.resize(k);t[0]=st[2][t[0]];for(int i=1;i<k;i++)t[i]=st[0][t[i]];trim(t);g=mul(g,t,k);}return g;}
pair<P,P> divrem(P a,const P&b,const P*irev=nullptr){trim(a);if(b.empty())throw runtime_error("division by zero");int n=deg(b),m=deg(a),k=m-n+1;if(k<=0)return {{},a};if(n==0){for(auto&x:a)x=mt[x][iv[b[0]]];return {a,{}};}if(k<48||n<48){P q(k);int inv=iv[b.back()];for(int i=k-1;i>=0;i--){int t=mt[a[i+n]][inv];q[i]=t;if(t)for(int j=0;j<=n;j++)a[i+j]=st[a[i+j]][mt[t][b[j]]];}a.resize(n);trim(a);trim(q);return {q,a};}P ar=revpad(a,m+1),br=revpad(b,n+1);P invp=irev?*irev:invseries(br,k);if((int)invp.size()>k)invp.resize(k);P qr=mul(ar,invp,k);P q=revpad(qr,k);P r=sub(a,mul(b,q));if(deg(r)>=n)throw runtime_error("fast division failed");return {q,r};}
P exactdiv(const P&a,const P&b){auto [q,r]=divrem(a,b);if(!r.empty())throw runtime_error("nonexact division");return q;}
P gcd(P a,P b){while(!b.empty()){auto r=divrem(move(a),b).second;a=move(b);b=move(r);}return monic(a);}
P deriv(const P&a){if(a.size()<=1)return {};P b(a.size()-1);for(size_t i=1;i<a.size();i++)b[i-1]=mt[i%19][a[i]];trim(b);return b;}
P root19(const P&a){P b((a.size()+18)/19);for(size_t i=0;i<a.size();i++){if(i%19&&a[i])throw runtime_error("not 19th power");if(i%19==0)b[i/19]=a[i];}trim(b);return b;}
P radical(P a){a=monic(a);if(a.size()<=1)return a;P d=deriv(a);if(d.empty())return radical(root19(a));P g=gcd(a,d);P h=exactdiv(a,g);cerr<<"radical deg "<<deg(a)<<" gcd "<<deg(g)<<"\n";if(g.size()<=1)return h;P r=radical(g);return monic(mul(h,exactdiv(r,gcd(h,r))));}
struct Mod{P f,irev;Mod(P a):f(monic(move(a))){if(deg(f)<1)return;irev=invseries(revpad(f,f.size()),f.size());}P reduce(P a)const{if(deg(a)<deg(f))return a;return divrem(move(a),f,&irev).second;}P product(const P&a,const P&b)const{return reduce(mul(a,b));}P frob(const P&a)const{P a2=product(a,a),a4=product(a2,a2),a8=product(a4,a4),a16=product(a8,a8);return product(product(a16,a2),a);} };
string pack(const P&a){string s;for(auto c:a)s+=char(c<10?'0'+c:'a'+c-10);return s;}void out(const string&path,int d,const P&a){ofstream f(path,ios::app);f<<d<<' '<<deg(a)<<' '<<pack(a)<<'\n';}
int main(int argc,char**argv){
 init();if(argc<3){cerr<<"usage inputpacked output-ddf [maxd] [resume]\n";return 1;}
 auto unpack=[](const string&s){P F;for(char c:s)F.push_back(c<='9'?c-'0':c-'a'+10);return F;};
 string prefix=argv[2],s;P F,x{0,1},p=x;int d=1,limit=argc>3?atoi(argv[3]):INT_MAX;bool resume=argc>4&&string(argv[4])=="resume";
 if(resume){ifstream in(prefix+".remaining");in>>d>>s;F=unpack(s);ifstream pf(prefix+".frob");int old=0;string ps;if(pf>>old>>ps &&old==d)p=unpack(ps);else{Mod M(F);for(int i=1;i<d;i++)p=M.frob(p);}cerr<<"RESUME d "<<d<<" degree "<<deg(F)<<"\n";}
 else {ifstream in(argv[1]);in>>s;F=radical(unpack(s));cerr<<"RADICAL degree "<<deg(F)<<"\n";{ofstream clear_file(prefix);}ofstream(prefix+".radical")<<pack(F)<<'\n';}
 while(deg(F)>=2*d&&d<=limit){Mod M(F);P prod{1};vector<P> traces;int begin=d;for(int i=0;i<32&&deg(F)>=2*d&&d<=limit;i++,d++){p=M.frob(p);traces.push_back(p);prod=M.product(prod,sub(p,x));}P found=gcd(F,prod);if(deg(found)>0){for(size_t i=0;i<traces.size();i++){int dd=begin+i;P h=gcd(found,sub(traces[i],x));if(deg(h)>0){if(deg(h)%dd)throw runtime_error("DDF wrong degree");out(prefix,dd,h);cerr<<"DDF "<<dd<<" degree "<<deg(h)<<"\n";F=exactdiv(F,h);found=exactdiv(found,h);if(deg(found)<=0)break;}}p=divrem(p,F).second;}cerr<<"DDF through "<<d-1<<" rem "<<deg(F)<<"\n";ofstream(prefix+".remaining")<<d<<' '<<pack(F)<<'\n';ofstream(prefix+".frob")<<d<<' '<<pack(p)<<'\n';}
 if(deg(F)>0&&deg(F)<2*d){out(prefix,deg(F),F);cerr<<"Final irreducible "<<deg(F)<<"\n";}}
