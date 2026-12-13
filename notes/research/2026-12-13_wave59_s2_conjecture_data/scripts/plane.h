/* points/lines of PG(2,q) from the GF tables in common.h */
static int N, (*PT)[3], *CODE2PT, *LOAD;
static void build_points(void) {
    N = q*q + q + 1; PT = malloc(sizeof(int[3]) * N); int k = 0;
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { PT[k][0] = 1; PT[k][1] = a; PT[k][2] = b; k++; }
    for (int b = 0; b < q; b++) { PT[k][0] = 0; PT[k][1] = 1; PT[k][2] = b; k++; }
    PT[k][0] = 0; PT[k][1] = 0; PT[k][2] = 1; k++;
    CODE2PT = malloc(sizeof(int) * q*q*q); for (int i = 0; i < q*q*q; i++) CODE2PT[i] = -1;
    for (int i = 0; i < N; i++) CODE2PT[code_of(PT[i])] = i;
}
static inline int dot(const int *a, const int *b) { return A(A(M(a[0],b[0]), M(a[1],b[1])), M(a[2],b[2])); }
static inline void cross(const int *a, const int *b, int *o) {
    o[0] = SUB(M(a[1],b[2]), M(a[2],b[1])); o[1] = SUB(M(a[2],b[0]), M(a[0],b[2])); o[2] = SUB(M(a[0],b[1]), M(a[1],b[0]));
}
/* lines use the same coordinate list: line i = {X : PT[i] . X = 0} */
static void compute_loads(void) {
    LOAD = calloc(N, sizeof(int));
    for (int L = 0; L < N; L++) for (int i = 0; i < n; i++) if (!dot(PT[L], S[i])) LOAD[L]++;
}
