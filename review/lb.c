/* Independent exhaustive solver for E(N).
   feasible(N,B): does there exist A subset [1,N-1] with #{n in [1,N]: r_A(n)!=1} <= B ?
   DFS deciding membership of k = 1,2,...,N-1 in order. After deciding k, r(k+1) is final.
   Lower bound on exceptions at a node = (#final n with r=0, incl. n=1) + (#n<=N with current count >=2)
   (counts only increase, so a count>=2 is a permanent exception). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int N, B;
static int cnt[512];
static int A[512], na;
static long long nodes;
static int found, best[512], nbest;

static int dfs(int k, int fixed0, int ge2) {
    nodes++;
    if (fixed0 + ge2 > B) return 0;
    if (k == N) { /* all of 1..N-1 decided, all n<=N final */
        found = 1; nbest = na; memcpy(best, A, sizeof(int)*na); return 1;
    }
    /* option 1: k in A */
    {
        int g = ge2, i;
        A[na++] = k;
        for (i = 0; i < na; i++) { int n = A[i] + k; if (n <= N) { if (++cnt[n] == 2) g++; } }
        int f = fixed0 + (cnt[k+1] == 0);
        int r = dfs(k+1, f, g);
        for (i = 0; i < na; i++) { int n = A[i] + k; if (n <= N) cnt[n]--; }
        na--;
        if (r) return 1;
    }
    /* option 2: k not in A */
    {
        int f = fixed0 + (cnt[k+1] == 0);
        if (dfs(k+1, f, ge2)) return 1;
    }
    return 0;
}

int main(int argc, char **argv) {
    N = atoi(argv[1]); B = atoi(argv[2]);
    memset(cnt, 0, sizeof cnt); na = 0; nodes = 0; found = 0;
    clock_t t0 = clock();
    int r;
    if (N == 1) { r = (1 <= B); }
    else r = dfs(1, 1 /* n=1 */, 0);
    double t = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("N=%d B=%d feasible=%d nodes=%lld time=%.2fs", N, B, r, nodes, t);
    if (r) { printf(" A="); for (int i = 0; i < nbest; i++) printf("%d,", best[i]); }
    printf("\n");
    return 0;
}
