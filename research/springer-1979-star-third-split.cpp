// Exact modular-sieved split trace search for third STAR point (C++17).
#include <array>
#include <vector>
#include <string>
#include <iostream>
#include <cstdint>
#include <chrono>
#include <boost/multiprecision/cpp_int.hpp>
using namespace std; using boost::multiprecision::cpp_int;
using M=array<uint64_t,4>; using BM=array<cpp_int,4>;
constexpr int64_t L=271830;
const int64_t J[8][4]={{135915,-407745,135915,135915},{135915,407745,-135915,135915},{-136407,-1355829,95571,408237},{408237,1355829,-95571,-136407},{-208232,-1295054,134246,480062},{480062,1295054,-134246,-208232},{207740,346970,-174590,64090},{64090,-346970,174590,207740}};
constexpr uint64_t M1=7ULL*11*19*23*29*31,M2=37ULL*43*47*53*59,M3=61ULL*67*71*73*79;
const vector<uint64_t> P1={7,11,19,23,29,31},P2={37,43,47,53,59},P3={61,67,71,73,79};
template<uint64_t p> M mm(M a,M b){return{(a[0]*b[0]+a[1]*b[2])%p,(a[0]*b[1]+a[1]*b[3])%p,(a[2]*b[0]+a[3]*b[2])%p,(a[2]*b[1]+a[3]*b[3])%p};}
BM bm(BM a,BM b){return{a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]};}
int64_t egcd(int64_t a,int64_t b,int64_t&x,int64_t&y){if(!b){x=1;y=0;return a;}int64_t u,v,g=egcd(b,a%b,u,v);x=v;y=u-a/b*v;return g;}
template<uint64_t p> array<M,8> matrices(){int64_t x,y; if(egcd(L,p,x,y)!=1)throw 1; x=(x+(int64_t)p)%p; array<M,8> r; for(int i=0;i<8;i++)for(int j=0;j<4;j++)r[i][j]=((J[i][j]%(int64_t)p+(int64_t)p)%p)*uint64_t(x)%p;return r;}
auto A1=matrices<M1>(),A2=matrices<M2>(),A3=matrices<M3>();
vector<vector<uint8_t>> allowed(vector<uint64_t> ps){vector<vector<uint8_t>> a;for(auto p:ps){vector<uint8_t>s(p),t(p);for(uint64_t x=0;x<p;x++)s[x*x%p]=1;for(uint64_t x=0;x<p;x++)t[x]=s[(x*x+p-4)%p];a.push_back(t);}return a;}
auto B1=allowed(P1),B2=allowed(P2),B3=allowed(P3);vector<uint8_t> filter1(M1);
bool filter(uint64_t t,const vector<uint64_t>&ps,const vector<vector<uint8_t>>&b){for(size_t j=0;j<ps.size();j++)if(!b[j][t%ps[j]])return false;return true;}
int word[24];uint64_t cnt=0,pass1=0,pass2=0,pass3=0,found=0;int maxLen=12;
template<uint64_t p> uint64_t eval(const array<M,8>&A,int n){M a={1,0,0,1};for(int j=0;j<n;j++)a=mm<p>(a,A[word[j]]);return(a[0]+a[3])%p;}
cpp_int gcd(cpp_int a,cpp_int b){while(b!=0){cpp_int t=a%b;a=b;b=t;}return a<0?-a:a;}
void exact(int n){BM a={1,0,0,1};cpp_int p=1;for(int j=0;j<n;j++){int i=word[j];BM b={J[i][0],J[i][1],J[i][2],J[i][3]};a=bm(a,b);p*=L;}cpp_int t=a[0]+a[3],disc=t*t-4*p*p;if(disc<0)return;cpp_int d=sqrt(disc);if(d*d!=disc)return;if(d==0 && a[1]==0 && a[2]==0 && a[0]==a[3])return;found++;if(found>10000)return;cpp_int g=gcd(t,p),h=gcd(d,p);cout<<"split "<<n<<" ";for(int j=0;j<n;j++)cout<<word[j];cout<<" trace "<<t/g<<"/"<<p/g<<" sqrt-disc "<<d/h<<"/"<<p/h<<"\n";if(d==0)cout<<"UNIPOTENT matrix numerator "<<a[0]<<" "<<a[1]<<" "<<a[2]<<" "<<a[3]<<" denominator "<<p<<"\n"; }
void dfs(M a,int n,int first,int last){if((last>>1)!=first){cnt++;auto t=(a[0]+a[3])%M1;if(filter1[t]){pass1++;if(filter(eval<M2>(A2,n),P2,B2)){pass2++;if(filter(eval<M3>(A3,n),P3,B3)){pass3++;exact(n);}}}}if(n==maxLen)return;for(int j=2*first;j<8;j++)if((j>>1)!=(last>>1)){word[n]=j;dfs(mm<M1>(a,A1[j]),n+1,first,j);}}
int main(int argc,char **argv){if(argc>1)maxLen=stoi(argv[1]);if(maxLen>16)return 2;for(uint64_t i=0;i<M1;i++)filter1[i]=filter(i,P1,B1);for(int f=0;f<4;f++){word[0]=2*f;dfs(A1[2*f],1,f,2*f);cerr<<"done first "<<f<<" cnt "<<cnt<<" passes "<<pass1<<","<<pass2<<","<<pass3<<" found "<<found<<"\n";}cerr<<"FINAL "<<cnt<<" "<<pass1<<" "<<pass2<<" "<<pass3<<" "<<found<<"\n";}
