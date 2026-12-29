#include <bits/stdc++.h>
using namespace std;

// Exact C6 core-face-cover audit. Unlike the original one-sided mask code,
// this records both face incidences at every original degree-two vertex.
int main() {
    const int n = 6;
    int id[6][6], C = 0;
    memset(id, -1, sizeof(id));
    for (int i=0;i<n;i++) for (int j=i+1;j<n;j++) {
        if (j==i+1 || (i==0 && j==n-1)) continue;
        id[i][j]=id[j][i]=C++;
    }
    if (C!=9) return 10;

    vector<array<int,3>> orders[6];
    for (int i=0;i<n;i++) {
        vector<int> a;
        for (int j=0;j<n;j++) if (id[i][j]>=0) a.push_back(j);
        sort(a.begin(),a.end());
        do { orders[i].push_back({a[0],a[1],a[2]}); }
        while (next_permutation(a.begin(),a.end()));
    }

    const int nd = 4*C + 2*n;
    const int E = nd/2, V = C+n;
    long long planar=0, core_cover=0;

    int rot[48], rev[48], pidx[6];
    for (int word=0; word<46656; ++word) {
        int z=word;
        for (int i=0;i<n;i++) {
            pidx[i]=z%6; z/=6;
        }
        for (int i=0;i<n;i++) {
            rot[4*C+2*i]=4*C+2*i+1;
            rot[4*C+2*i+1]=4*C+2*i;
        }
        for (int i=0;i<n;i++) {
            int prev=4*C+2*i;
            for (int j: orders[i][pidx[i]]) {
                int h=4*id[i][j]+(i>j);
                int arr=h+2;
                rev[prev]=arr; rev[arr]=prev;
                prev=h;
            }
            int arr=4*C+2*((i+1)%n)+1;
            rev[prev]=arr; rev[arr]=prev;
        }

        for (int signs=0; signs<512; ++signs) {
            for (int k=0;k<C;k++) {
                int a=4*k, b=a+1, c=a+2, d=a+3;
                if ((signs>>k)&1) swap(b,d);
                rot[a]=b; rot[b]=c; rot[c]=d; rot[d]=a;
            }

            bool seen[48]={false};
            int face_of[48];
            fill(face_of,face_of+nd,-1);
            int F=0;
            for (int h=0;h<nd;h++) if (!seen[h]) {
                int x=h;
                do {
                    if (seen[x]) {
                        if (x!=h) return 11;
                        break;
                    }
                    seen[x]=true;
                    face_of[x]=F;
                    x=rot[rev[x]];
                } while (x!=h);
                ++F;
            }

            if (V-E+F!=2) continue;
            ++planar;

            vector<int> masks(F,0);
            for (int i=0;i<n;i++) {
                const int d0=4*C+2*i;
                const int d1=d0+1;
                const int f0=face_of[d0];
                const int f1=face_of[d1];
                if (f0<0 || f1<0) return 12;
                if (f0==f1) {
                    // In a connected Eulerian planar graph this would mean
                    // that an incident edge is a bridge.
                    cerr << "Unexpected coincident sides at vertex " << i
                         << " for order code " << word
                         << " and sign code " << signs << "\n";
                    return 13;
                }
                masks[f0] |= 1<<i;
                masks[f1] |= 1<<i;
            }

            for (int mask:masks) {
                bool covers=true;
                for (int i=0;i<n;i++) {
                    if (!(mask & ((1<<i)|(1<<((i+1)%n))))) {
                        covers=false; break;
                    }
                }
                if (covers) {
                    ++core_cover;
                    cout << "CORE COVER witness order=" << word
                         << " signs=" << signs << " mask=" << mask << "\n";
                    for (int i=0;i<n;i++) {
                        for (int j:orders[i][pidx[i]]) cout << j;
                        cout << " ";
                    }
                    cout << "\n";
                    return 0;
                }
            }
        }
    }
    cout << "planar=" << planar
         << " two_sided_core_face_vertex_covers=" << core_cover << "\n";
    return 0;
}
