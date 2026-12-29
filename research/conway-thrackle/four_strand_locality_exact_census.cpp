#include <bits/stdc++.h>
using namespace std;
int genus(int n,const vector<vector<int>>&ord,int sign){
 int ids[8][8]={},k=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)ids[i][j]=ids[j][i]=k++;
 int V=k,nd=4*k+2*n, E=nd/2;vector<int> rot(nd),rev(nd,-1);
 auto plus=[&](int i,int j){return 4*ids[i][j]+(i<j?0:1);};
 auto minus=[&](int i,int j){return 4*ids[i][j]+(i<j?2:3);};
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int s=4*ids[i][j];vector<int> r={(s+0),(s+1),(s+2),(s+3)};if((sign>>ids[i][j])&1)swap(r[1],r[3]);for(int h=0;h<4;h++)rot[r[h]]=r[(h+1)%4];}
 for(int i=0;i<n;i++){int a=4*k+2*i,b=a+1;rot[a]=a;rot[b]=b;int prev=a;for(int j:ord[i]){int cur=minus(i,j);rev[prev]=cur;rev[cur]=prev;prev=plus(i,j);}rev[prev]=b;rev[b]=prev;}
 int f=0;vector<bool>vis(nd);for(int d=0;d<nd;d++)if(!vis[d]){f++;int x=d;do{vis[x]=1;x=rot[rev[x]];}while(x!=d);}
 return (2-(V+2*n)+E-f)/2;
}
int main(){
 vector<vector<int>> perms3,perms4;
 vector<int> p={0,1,2};do{perms3.push_back(p);}while(next_permutation(p.begin(),p.end()));p={0,1,2,3};do{perms4.push_back(p);}while(next_permutation(p.begin(),p.end()));
 uint64_t L[1296]={};for(int x=0;x<1296;x++){int y=x;vector<vector<int>> O(4);for(int i=0;i<4;i++){vector<int> a;for(int j=0;j<4;j++)if(j!=i)a.push_back(j);for(int j:perms3[y%6])O[i].push_back(a[j]);y/=6;}for(int s=0;s<64;s++)if(genus(4,O,s)==0)L[x]|=1ULL<<s;}
 int id[5][5],cnt=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)id[i][j]=id[j][i]=cnt++;
 vector<array<int,4>> subsets;for(int omit=0;omit<5;omit++){array<int,4> a;int k=0;for(int i=0;i<5;i++)if(i!=omit)a[k++]=i;subsets.push_back(a);}
 int localSign[5][1024]={};for(int omit=0;omit<5;omit++)for(int s=0;s<1024;s++){int k=0;auto a=subsets[omit];for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)localSign[omit][s]|=((s>>id[a[i]][a[j]])&1)<<k++;}
 bitset<1024> lifted[5][1296];for(int omit=0;omit<5;omit++)for(int x=0;x<1296;x++)for(int s=0;s<1024;s++)if((L[x]>>localSign[omit][s])&1)lifted[omit][x].set(s);
 int codes[5][5][24]={};for(int omit=0;omit<5;omit++)for(int i=0;i<5;i++)if(i!=omit)for(int pi=0;pi<24;pi++){vector<int>a,b;for(int j=0;j<5;j++)if(j!=i)a.push_back(j);for(int j:perms4[pi])if(a[j]!=omit)b.push_back(a[j]);auto c=b;sort(c.begin(),c.end());for(int t=0;t<3;t++)b[t]=find(c.begin(),c.end(),b[t])-c.begin();codes[omit][i][pi]=find(perms3.begin(),perms3.end(),b)-perms3.begin();}
 long long patterns=0,surv=0;for(int i1=0;i1<24;i1++)for(int i2=0;i2<24;i2++)for(int i3=0;i3<24;i3++)for(int i4=0;i4<24;i4++){int pos[5]={0,i1,i2,i3,i4};bitset<1024> ok;ok.set();for(int omit=0;omit<5&&ok.any();omit++){int code=0,m=1;for(int i=0;i<5;i++)if(i!=omit){code+=m*codes[omit][i][pos[i]];m*=6;}ok&=lifted[omit][code];}if(ok.none())continue;patterns++;
 vector<vector<int>> O(5);for(int i=0;i<5;i++){vector<int>a;for(int j=0;j<5;j++)if(j!=i)a.push_back(j);for(int j:perms4[pos[i]])O[i].push_back(a[j]);}
 for(int s=0;s<1024;s++)if(ok[s]){surv++;int g=genus(5,O,s);if(g){cout<<"FOUND genus "<<g<<" sign "<<s<<" orders";for(auto o:O){cout<<" [";for(int j:o)cout<<j;cout<<"]";}cout<<"\n";return 0;}}}
 cout<<"NO counterexample orders "<<patterns<<" signed "<<surv<<"\n";
}
