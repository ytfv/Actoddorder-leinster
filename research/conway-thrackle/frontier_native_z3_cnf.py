import ctypes as C,sys,time
z=C.CDLL("libz3.so.4")
P=C.c_void_p;U=C.c_uint;I=C.c_int;S=C.c_char_p
def fn(name,args,res=P):
 f=getattr(z,'Z3_'+name);f.argtypes=args;f.restype=res;return f
mk_config=fn('mk_config',[]);set_param_value=fn('set_param_value',[P,S,S],None)
mk_context=fn('mk_context',[P]);mk_tactic=fn('mk_tactic',[P,S]);mk_solver_from_tactic=fn('mk_solver_from_tactic',[P,P]);inc=fn('solver_inc_ref',[P,P],None);mk_int_symbol=fn('mk_int_symbol',[P,I]);mk_bool_sort=fn('mk_bool_sort',[P]);mk_const=fn('mk_const',[P,P,P]);mk_not=fn('mk_not',[P,P]);mk_or=fn('mk_or',[P,U,P]);mk_false=fn('mk_false',[P]);ass=fn('solver_assert',[P,P,P],None);check=fn('solver_check',[P,P],I);get_reason=fn('solver_get_reason_unknown',[P,P],S);get_statistics=fn('solver_get_statistics',[P,P]);statistics_to_string=fn('stats_to_string',[P,P],S)
cfg=mk_config();set_param_value(cfg,b'timeout',sys.argv[1].encode());ctx=mk_context(cfg);sol=mk_solver_from_tactic(ctx,mk_tactic(ctx,b'sat'));inc(ctx,sol)
hdr=sys.stdin.readline().split();n,m=map(int,hdr[2:]);print("input",n,m,flush=True)
bs=mk_bool_sort(ctx);a=[0]+[mk_const(ctx,mk_int_symbol(ctx,i),bs) for i in range(1,n+1)];neg=[0]+[mk_not(ctx,x) for x in a[1:]]
# for negative literal, negative index in concatenated table points to positive literal's negation
lits=a+neg[:0:-1]
start=time.time();cl=0
for line in sys.stdin:
 v=list(map(int,line.split()))
 if not v:continue
 if v[-1]!=0:raise ValueError("invalid DIMACS")
 v=v[:-1]
 ass(ctx,sol,mk_false(ctx) if not v else lits[v[0]] if len(v)==1 else mk_or(ctx,len(v),(P*len(v))(*[lits[i] for i in v])))
 cl+=1
print("loaded",cl,"seconds",time.time()-start,flush=True)
if cl!=m:raise ValueError("clauses mismatch")
start=time.time();r=check(ctx,sol);print("result",r,"seconds",time.time()-start, get_reason(ctx,sol),flush=True)
print(statistics_to_string(ctx,get_statistics(ctx,sol)).decode(),flush=True)
