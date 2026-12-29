#include <bits/stdc++.h>
using namespace std;
int main(){int n=6,id[6][6],pairs[9][2],C=0;memset(id,-1,sizeof id);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(j!=i+1&&!(i==0&&j==5)){id[i][j]=id[j][i]=C;pairs[C][0]=i;pairs[C][1]=j;C++;}vector<vector<array<int,3>>> O(n);for(int i=0;i<n;i++){vector<int> a;for(int j=0;j<n;j++)if(id[i][j]>=0)a.push_back(j);do{O[i].push_back({a[0],a[1],a[2]});}while(next_permutation(a.begin(),a.end()));}
 int nd=4*C+2*n,E=nd/2,V=C+n,rot[48],rev[48],pidx[6]={},face=0;long long planar=0,half=0;
 // endpoint darts: at vertex i, outgoing 4C+2i; incoming 4C+2i+1.
 for(int i=0;i<n;i++){rot[4*C+2*i]=4*C+2*i+1;rot[4*C+2*i+1]=4*C+2*i;}
 for(int word=0;word<46656;word++){int z=word;for(int i=0;i<n;i++){pidx[i]=z%6;z/=6;int prev=4*C+2*i;for(int j:O[i][pidx[i]]){int h=4*id[i][j]+(i>j),arr=h+2;rev[prev]=arr;rev[arr]=prev;prev=h;}int arr=4*C+2*((i+1)%n)+1;rev[prev]=arr;rev[arr]=prev;}
 for(int s=0;s<512;s++){for(int k=0;k<C;k++){int a=4*k,b=a+1,c=a+2,d=a+3;if(s>>k&1)swap(b,d);rot[a]=b;rot[b]=c;rot[c]=d;rot[d]=a;}uint64_t seen=0;int f=0;bool H=false;for(int h=0;h<nd;h++)if(!(seen>>h&1)){int x=h,mask=0;f++;do{seen|=1ULL<<x;if(x>=4*C)mask|=1<<((x-4*C)/2);x=rot[rev[x]];}while(x!=h);if((mask&21)==21||(mask&42)==42)H=true;}if(V-E+f==2){planar++;int cr[36],fc[36],cnt=0;for(int h=0;h<36;h++)fc[h]=-1;
for(int h=0;h<36;h++){int t=rot[h];while(rev[t]>=36)t=rot[t];cr[h]=t;}
for(int h=0;h<36;h++)if(rev[h]<36&&fc[h]<0){int x=h;do{fc[x]=cnt;x=cr[rev[x]];}while(x!=h);cnt++;}
vector<int> masks(cnt);for(int i=0;i<n;i++){int a=rev[36+2*i],b=rev[36+2*i+1],fa=fc[cr[a]],fb=fc[cr[b]];if(fa!=fb){cerr<<"BAD";return 2;}masks[fa]|=1<<i;}
for(int mask:masks){bool cov=true;for(int i=0;i<n;i++)if(!(mask&((1<<i)|(1<<((i+1)%n)))))cov=false;if(cov){half++;cout<<"CORE COVER "<<word<<" "<<s<<" "<<mask<<"\n";for(int i=0;i<n;i++){for(int j:O[i][pidx[i]])cout<<j;cout<<" ";}cout<<"\n";return 0;}}
}}}
 cout<<"planar "<<planar<<" half "<<half<<"\n";
}
