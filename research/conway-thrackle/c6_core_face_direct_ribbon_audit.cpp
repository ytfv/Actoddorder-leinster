#include <bits/stdc++.h>
using namespace std;

struct DSU {
    vector<int> p, sz;
    explicit DSU(int n): p(n), sz(n,1) { iota(p.begin(),p.end(),0); }
    int find(int x) { return p[x]==x ? x : p[x]=find(p[x]); }
    void unite(int a,int b) {
        a=find(a); b=find(b);
        if(a==b) return;
        if(sz[a]<sz[b]) swap(a,b);
        p[b]=a; sz[a]+=sz[b];
    }
};

int main() {
    const int n=6;
    int id[6][6], C=0;
    memset(id,-1,sizeof(id));
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++)
        if(j!=i+1 && !(i==0 && j==n-1)) id[i][j]=id[j][i]=C++;
    if(C!=9) return 10;

    vector<array<int,3>> orders[6];
    for(int i=0;i<n;i++) {
        vector<int> a;
        for(int j=0;j<n;j++) if(id[i][j]>=0) a.push_back(j);
        sort(a.begin(),a.end());
        do { orders[i].push_back({a[0],a[1],a[2]}); }
        while(next_permutation(a.begin(),a.end()));
    }

    const int nd=4*C+2*n, E=nd/2, V=C+n;
    long long planar=0, coreCover=0, total=0;
    map<string,long long> componentPatterns;
    int rot[48], rev[48], pidx[6];

    for(int word=0;word<46656;word++) {
        int z=word;
        for(int i=0;i<n;i++) { pidx[i]=z%6; z/=6; }

        for(int i=0;i<n;i++) {
            rot[4*C+2*i]=4*C+2*i+1;
            rot[4*C+2*i+1]=4*C+2*i;
        }
        for(int i=0;i<n;i++) {
            int prev=4*C+2*i;
            for(int j:orders[i][pidx[i]]) {
                int h=4*id[i][j]+(i>j), arr=h+2;
                rev[prev]=arr; rev[arr]=prev; prev=h;
            }
            int arr=4*C+2*((i+1)%n)+1;
            rev[prev]=arr; rev[arr]=prev;
        }

        for(int signs=0;signs<512;signs++) {
            total++;
            for(int k=0;k<C;k++) {
                int a=4*k,b=a+1,c=a+2,d=a+3;
                if((signs>>k)&1) swap(b,d);
                rot[a]=b; rot[b]=c; rot[c]=d; rot[d]=a;
            }

            bool seen[48]={false};
            int faceOf[48];
            fill(faceOf,faceOf+nd,-1);
            int F=0;
            for(int h=0;h<nd;h++) if(!seen[h]) {
                int x=h;
                do {
                    if(seen[x]) { if(x!=h) return 11; break; }
                    seen[x]=true;
                    faceOf[x]=F;
                    x=rot[rev[x]];
                } while(x!=h);
                ++F;
            }
            if(V-E+F!=2) continue;
            ++planar;

            // Removing the crossing-free terminal arc through original
            // vertex i merges the two full faces incident with its darts.
            DSU dsu(F);
            for(int i=0;i<n;i++) {
                int d0=4*C+2*i, d1=d0+1;
                int f0=faceOf[d0], f1=faceOf[d1];
                if(f0<0 || f1<0) return 12;
                if(f0==f1) return 13;
                dsu.unite(f0,f1);
            }

            map<int,vector<int>> byComponent;
            for(int i=0;i<n;i++)
                byComponent[dsu.find(faceOf[4*C+2*i])].push_back(i);
            vector<vector<int>> components;
            for(auto &entry:byComponent) components.push_back(entry.second);
            sort(components.begin(),components.end());

            ostringstream key;
            key << "[";
            for(size_t z=0;z<components.size();z++) {
                if(z) key << ",";
                key << "[";
                for(size_t j=0;j<components[z].size();j++) {
                    if(j) key << ",";
                    key << components[z][j];
                }
                key << "]";
            }
            key << "]";
            componentPatterns[key.str()]++;

            for(const auto &component:components) {
                int mask=0;
                for(int i:component) mask|=1<<i;
                bool cover=true;
                for(int i=0;i<n;i++)
                    if(!(mask&((1<<i)|(1<<((i+1)%n))))) { cover=false; break; }
                if(cover) {
                    ++coreCover;
                    cout << "CORE COVER witness order=" << word
                         << " signs=" << signs << " mask=" << mask << "\n";
                    return 0;
                }
            }
        }
    }

    cout << "total=" << total << " planar=" << planar
         << " core_face_vertex_covers=" << coreCover << "\n";
    for(const auto &entry:componentPatterns)
        cout << entry.first << " : " << entry.second << "\n";
    return 0;
}
