"""Trace-matrix constraints for remaining four-order-three short patterns."""
import runpy
from pathlib import Path
import sympy as s
ns=runpy.run_path(str(Path(__file__).with_name("springer-1979-singular-torsion.py")))
x,y,z,t=map(ns.get,("x","y","z","t"))
F=ns["F"]
trace=ns["word_trace"]
def modF(p):
    return s.factor(s.rem(s.expand(p),F,t))
def run(name,words):
    m=s.Matrix([trace(w) for w in words])
    G=s.Matrix(4,4,lambda i,j:modF(trace(words[i]+words[j])))
    w=s.Matrix([0,m[1],m[2],m[3]])
    det=modF(G.det(method="domain-ge"))
    adj=G.adjugate()
    # adjugate entries reduced first to keep products small
    adj=adj.applyfunc(modF)
    p=modF((m.T*adj*w)[0]-det)
    q=modF((w.T*adj*w)[0]+det)
    print("PATTERN",name,words,flush=True)
    print("DET_GRAM",det,flush=True)
    print("TRACE1",p,flush=True)
    print("DET1",q,flush=True)
    print("GCD",s.factor(s.gcd(p,q)),flush=True)
    # The positive-dimensional coupled systems are not claimed solved.
if __name__=="__main__":
    run("hadamard-star",["024","124","034","025"])
    run("odd-distance-star",["024","035","125","134"])
