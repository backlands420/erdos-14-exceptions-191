import subprocess,sys,time,json
def exc(A,N):
    r=[0]*(N+1);A=sorted(a for a in A if a<N)
    for i,a in enumerate(A):
        for b in A[i:]:
            if a+b<=N: r[a+b]+=1
            else: break
    return sum(1 for n in range(1,N+1) if r[n]!=1)
def local(W,N,E):
    S=set(a for a in W if a<N)
    for x in range(1,N):
        if x not in S and exc(S|{x},N)<=E: return sorted(S|{x})
    for y in sorted(S,reverse=True):
        for x in range(1,N):
            if x not in S:
                T=(S-{y})|{x}
                if exc(T,N)<=E: return sorted(T)
    return None
def par(N,T,P=4):
    ps=[subprocess.Popen(['./e14p',str(N),str(T),str(P),str(i)],stdout=subprocess.PIPE,text=True) for i in range(P)]
    res=None; nodes=0
    while ps:
        for p in list(ps):
            if p.poll() is not None:
                o=p.stdout.read(); ps.remove(p); nodes+=int(o.split('nodes=')[1])
                if 'FOUND' in o and res is None:
                    res=list(map(int,o.split('A=')[1].split()[0].split(',')))
                    for q in ps: q.kill(); q.wait()
                    ps=[]; break
        time.sleep(0.05)
    return res,nodes
import json as J
last=J.loads(open('table.jsonl').read().strip().split('\n')[-1])
N0,E,W=last['N']+1,last['E'],last['witness']
out=open('table.jsonl','a')
for N in range(N0,1000):
    t=time.time(); how='reuse'; nodes=0
    if exc(W,N)<=E: pass
    elif (L:=local(W,N,E)) is not None: W=L; how='local'
    else:
        res,nodes=par(N,E+1)
        if res: W=res; how='search'
        else: E+=1; how='NONE(lower bound proved)'
    assert exc(W,N)<=E
    rec=dict(N=N,E=E,witness=[a for a in W if a<N],how=how,nodes=nodes,sec=round(time.time()-t,2))
    out.write(json.dumps(rec)+'\n'); out.flush()
    print(N,E,how,nodes,rec['sec'],flush=True)
