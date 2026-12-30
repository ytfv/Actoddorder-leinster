from fractions import Fraction as Q
from math import isqrt
import sys
L=271830
J=[(135915,-407745,135915,135915),(135915,407745,-135915,135915),(-136407,-1355829,95571,408237),(408237,1355829,-95571,-136407),(-208232,-1295054,134246,480062),(480062,1295054,-134246,-208232),(207740,346970,-174590,64090),(64090,-346970,174590,207740)]
def mul(a,b):
    return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
cnt=found=0
for line in open(sys.argv[1]):
    w=line.strip()
    if not w: continue
    cnt+=1
    a=(1,0,0,1)
    for i in w: a=mul(a,J[int(i)])
    p=L**len(w); t=a[0]+a[3]; D=t*t-4*p*p
    if D<0: continue
    q=isqrt(D)
    if q*q!=D: continue
    if q==0 and a[1]==0 and a[2]==0 and a[0]==a[3]: continue
    found+=1
    points=[]
    for l in ((Q(t+q,2*p)),Q(t-q,2*p)):
        y=l-Q(a[0],p)
        if y: points.append(str(Q(a[1],p)/y))
        else: points.append("inf")
    print("split",w,"trace",Q(t,p),"sqrt-disc",Q(q,p),"points",points)
    if q==0: print("UNIPOTENT",*[str(Q(x,p)) for x in a])
print("TOTAL modular survivors",cnt,"exact split",found)
