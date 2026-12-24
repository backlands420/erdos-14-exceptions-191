#!/usr/bin/env python3
"""Erdos #14 finite version. Checks data/table.jsonl (standard library only, seconds).
E(N) = min over A subset {1..N-1} of #{1<=n<=N : r_A(n) != 1}, r_A(n) = #unordered pairs a<=b in A with a+b=n.
Checks: (1) every witness lies in [1,N-1] and has exactly E(N) exceptions (upper bounds);
(2) N=1..80 agree with OEIS A402845 / the site's July 2026 report;
(3) E is nondecreasing with steps 0/+1, so lower bounds are needed only at jump points,
    which are listed and matched against the exhaustive-search logs in logs/lower_bounds.txt;
(4) the explicit family A_N = {1,2,5,7,14,16,19,20} U {8j+4 : j>=3} gives floor(N/8)+4 exceptions for 48<=N<=1000."""
import json, re, sys
OEIS = [1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,5,5,5,5,5,5,5,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,
        8,8,8,9,9,9,9,9,9,10,10,10,10,10,10,10,10,10,10,11,11,11,11,12,12,12,12,12,13,13]
def exceptions(A, N):
    r = [0]*(N+1); A = sorted(set(A))
    for i, a in enumerate(A):
        for b in A[i:]:
            if a+b > N: break
            r[a+b] += 1
    return sum(1 for n in range(1, N+1) if r[n] != 1)
rows = [json.loads(l) for l in open('data/table.jsonl')]
E = {d['N']: d['E'] for d in rows}
ok = True
for d in rows:
    N, A = d['N'], d['witness']
    if not all(1 <= a <= N-1 for a in A) or len(set(A)) != len(A): print('bad witness range', N); ok = False
    if exceptions(A, N) != d['E']: print('witness count mismatch', N); ok = False
for N in range(1, 81):
    if E[N] != OEIS[N-1]: print('mismatch with A402845 at', N); ok = False
Ns = sorted(E); assert Ns == list(range(1, Ns[-1]+1))
jumps = [N for N in Ns if N > 1 and E[N] == E[N-1]+1]
for N in Ns[1:]:
    if E[N]-E[N-1] not in (0, 1): print('bad step', N); ok = False
logged = {}
for line in open('logs/lower_bounds.txt'):
    m = re.match(r'N=(\d+) T=(\d+) NONE', line)
    if m: logged[int(m.group(1))] = int(m.group(2))
for N in jumps:
    if N > 80 and logged.get(N) != E[N]:
        print('no exhaustive "no set with < E exceptions" log for jump', N); ok = False
S = [1,2,5,7,14,16,19,20]
for N in range(48, 1001):
    if exceptions(S + [8*j+4 for j in range(3, N) if 8*j+4 < N], N) != N//8 + 4: print('family fails at', N); ok = False
print('rows', len(rows), 'N=1..%d' % Ns[-1]); print('jump points above 80:', [N for N in jumps if N > 80])
print('E(N)=floor(N/8)+4 exactly for N in', [N for N in Ns if E[N] == N//8+4][0], '..', Ns[-1], ':', all(E[N] == N//8+4 for N in Ns if N >= 90))
print('ALL CHECKS PASSED' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
