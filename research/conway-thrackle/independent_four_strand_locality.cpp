#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

static int pid(int n,int i,int j) {
    if(i>j) swap(i,j);
    int r=0;
    for(int k=0;k<i;k++) r+=n-k-1;
    return r+j-i-1;
}

static vector<vector<int>> perms(int n) {
    vector<int> p(n); iota(p.begin(),p.end(),0);
    vector<vector<int>> out;
    do out.push_back(p); while(next_permutation(p.begin(),p.end()));
    return out;
}

// Ribbon genus from independent dart permutations.
// Each strand is an oriented path through its crossings; crossing rotations
// alternate the two strand darts, with the sign bit swapping the second/fourth.
static int genus(int n,const vector<vector<int>>& order,uint64_t signs) {
    const int C=n*(n-1)/2, nd=4*C+2*n;
    vector<int> rot(nd,-1),twin(nd,-1);
    auto plus=[&](int i,int j) {
        return 4*pid(n,i,j)+(i<j?0:1);
    };
    auto minus=[&](int i,int j) {
        return 4*pid(n,i,j)+(i<j?2:3);
    };
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) {
        int b=4*pid(n,i,j);
        array<int,4> r{b,b+1,b+2,b+3};
        if((signs>>pid(n,i,j))&1ULL) swap(r[1],r[3]);
        for(int k=0;k<4;k++) rot[r[k]]=r[(k+1)&3];
    }
    for(int i=0;i<n;i++) {
        int start=4*C+2*i, finish=start+1;
        rot[start]=start; rot[finish]=finish;
        int previous=start;
        for(int j:order[i]) {
            int arrival=minus(i,j);
            twin[previous]=arrival; twin[arrival]=previous;
            previous=plus(i,j);
        }
        twin[previous]=finish; twin[finish]=previous;
    }
    vector<unsigned char> seen(nd,0);
    int F=0;
    for(int d=0;d<nd;d++) if(!seen[d]) {
        ++F; int x=d;
        while(!seen[x]) { seen[x]=1; x=rot[twin[x]]; }
        if(x!=d) abort();
    }
    int V=C+2*n, E=n*n, chi=2-V+E-F;
    if(chi<0 || chi%2) abort();
    return -chi/2+1; // genus = (2 - V + E - F)/2
}

int main() {
    const auto p3=perms(3), p4=perms(4);
    uint64_t allowed4[1296]{};
    // All 6^4 four-strand order tuples, all 2^6 rotation signatures.
    for(int code=0;code<1296;code++) {
        int z=code; vector<vector<int>> O(4);
        for(int i=0;i<4;i++) {
            vector<int> nbr;
            for(int j=0;j<4;j++) if(j!=i) nbr.push_back(j);
            auto pi=p3[z%6]; z/=6;
            for(int k:pi) O[i].push_back(nbr[k]);
        }
        for(int s=0;s<64;s++)
            if(genus(4,O,s)==0) allowed4[code]|=1ULL<<s;
    }

    int subsets[5][4], pair5[5][5]{};
    for(int i=0;i<5;i++) for(int j=i+1;j<5;j++)
        pair5[i][j]=pair5[j][i]=pid(5,i,j);
    for(int omit=0;omit<5;omit++) {
        int k=0;
        for(int i=0;i<5;i++) if(i!=omit) subsets[omit][k++]=i;
    }

    // lifted[omit][local order code] is the set of global 10-bit signs
    // whose restriction to this four-set passes its exact genus-zero test.
    array<array<array<uint64_t,16>,1296>,5> lifted{};
    for(int omit=0;omit<5;omit++)
        for(int code=0;code<1296;code++)
            for(int s=0;s<1024;s++) {
                int ls=0,bit=0;
                for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) {
                    if((s>>pair5[subsets[omit][i]][subsets[omit][j]])&1)
                        ls|=1<<bit;
                    ++bit;
                }
                if((allowed4[code]>>ls)&1ULL)
                    lifted[omit][code][s>>6]|=1ULL<<(s&63);
            }

    long long survivingOrders=0,survivingSigns=0;
    // Relabel the four nonzero strands by their order on strand 0.
    // Thus strand 0 is fixed and the other four orders range over 24 choices.
    for(int a=0;a<24;a++) for(int b=0;b<24;b++)
    for(int c=0;c<24;c++) for(int d=0;d<24;d++) {
        int pos[5]={0,a,b,c,d};
        vector<vector<int>> O(5);
        for(int i=0;i<5;i++) {
            vector<int> nbr;
            for(int j=0;j<5;j++) if(j!=i) nbr.push_back(j);
            for(int k:p4[pos[i]]) O[i].push_back(nbr[k]);
        }

        array<uint64_t,16> candidates;
        candidates.fill(~uint64_t(0));
        for(int omit=0;omit<5;omit++) {
            int code=0,mult=1;
            for(int i=0;i<5;i++) if(i!=omit) {
                vector<int> local;
                for(int j:O[i]) if(j!=omit) local.push_back(j);
                vector<int> sorted=local;
                sort(sorted.begin(),sorted.end());
                vector<int> relative;
                for(int j:local)
                    relative.push_back(int(lower_bound(sorted.begin(),sorted.end(),j)-sorted.begin()));
                int pi=0;
                while(pi<6 && p3[pi]!=relative) ++pi;
                if(pi==6) abort();
                code+=mult*pi; mult*=6;
            }
            for(int w=0;w<16;w++) candidates[w]&=lifted[omit][code][w];
        }

        bool any=false;
        for(uint64_t w:candidates) if(w) { any=true; break; }
        if(!any) continue;
        ++survivingOrders;
        for(int w=0;w<16;w++) {
            uint64_t bits=candidates[w];
            while(bits) {
                int k=__builtin_ctzll(bits); bits&=bits-1;
                int signs=64*w+k;
                ++survivingSigns;
                if(genus(5,O,static_cast<uint64_t>(signs))!=0) {
                    cerr<<"COUNTEREXAMPLE order "<<a<<","<<b<<","<<c<<","<<d
                        <<" signs "<<signs<<"\n";
                    return 2;
                }
            }
        }
    }
    cout<<"NO counterexample orders "<<survivingOrders
        <<" signed "<<survivingSigns<<"\n";
}