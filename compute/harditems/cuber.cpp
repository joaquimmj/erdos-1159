// Cube generator on top of the CaDiCaL library: breadth-first, at each node the split literal is
// CaDiCaL::Solver::lookahead() under the node's literals as assumptions (generate_cubes() of CaDiCaL 3.1.0 returns
// internal literals, so it is not used).  Every node of depth `depth` is printed, including nodes that lookahead found
// refuted (they are cheap to refute again with a proof), so the printed cubes always form a complete binary tree
// prefix: their negations alone are UNSAT (checked anyway by every run, ENCODING.md §13.1 (b)).
// usage: cuber <cnf> <depth>  -> one cube per line "a l1 l2 ... 0"
// build: g++ -O2 -o cuber cuber.cpp -I $CADICAL/src $CADICAL/build/libcadical.a
#include "cadical.hpp"
#include <cstdio>
#include <cstdlib>
#include <vector>
int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: cuber cnf depth\n"); return 1; }
  CaDiCaL::Solver s; int vars = 0;
  s.set("quiet", 1);
  const char *err = s.read_dimacs(argv[1], vars, 1);
  if (err) { fprintf(stderr, "read error: %s\n", err); return 1; }
  int depth = atoi(argv[2]);
  std::vector<std::vector<int>> cur{{}}, nxt;
  int refuted = 0;
  for (int d = 0; d < depth; d++) {
    nxt.clear();
    for (auto &c : cur) {
      for (int l : c) s.assume(l);
      int l = s.lookahead();
      int st = s.status();
      if (st == 20 || l == 0) { refuted += (st == 20); nxt.push_back(c); s.reset_assumptions(); continue; }
      auto a = c; a.push_back(l); auto b = c; b.push_back(-l);
      nxt.push_back(a); nxt.push_back(b); s.reset_assumptions();
    }
    cur.swap(nxt);
  }
  fprintf(stderr, "c cubes %zu (nodes not split: refuted %d)\n", cur.size(), refuted);
  for (auto &c : cur) { printf("a"); for (int l : c) printf(" %d", l); printf(" 0\n"); }
  return 0;
}
