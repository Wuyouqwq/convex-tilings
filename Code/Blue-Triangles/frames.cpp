// Square tilings by congruent convex polygons and equilateral triangles.
// One (B,H,K) per invocation. See README.md for the exact search protocol.
// K is set at compilation. H <= 6, there are at most twelve graph vertices,
// and at most 30 edges and 20 bounded faces by planarity.
//
// Vertex numbers are blue [0,B), yellow [B,W), walls [W,W+4).
// Here W denotes the first wall vertex. The square side is length column L-1.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#ifdef NDEBUG
#error "Keep assertions enabled."
#endif
using namespace std;
#ifndef DIMENSION
#define DIMENSION 5
#endif
constexpr int K = DIMENSION, L = K + 7, NP = 12;
int B, H, W, charge;
int sides(int x) { return x >= W ? 1 : x >= B ? 3 : K; }
int lenid(int x, int e) { return x >= W ? L - 1 : x >= B ? K + x - B : e; }
using I = long long;
template <int N> using Row = array<I, N>;

// An exact reduced row space, stored by pivot column. Zero rows are absent.
// A false return only tests a necessary condition for strict feasibility.
// Every product below has magnitude below 10^18, checked before multiplying.
template <int N> struct Sys {
  Row<N> r[N]{};

  // Pivots sorted, rows normalized. The last coordinate for angle rows has
  // the sign of RHS, for side rows all entries are homogeneous.
  bool add(Row<N> b) {
    auto norm = [](Row<N> &b) {
      I g = 0;
      for (I t : b)
        g = gcd(g, t);
      if (g > 1)
        for (auto &t : b)
          t /= g;
    };
    auto elim = [&](Row<N> &b, Row<N> &a, int i) {
      if (b[i]) {
        I z = b[i];
        for (int j = 0; j < N; j++) {
          assert(abs(b[j]) < 1000000000LL && abs(a[j]) < 1000000000LL);
          b[j] = b[j] * a[i] - a[j] * z;
        }
        norm(b);
      }
    };
    auto valid = [](const Row<N> &b) {
      for (auto t : b)
        assert(abs(t) < 1000000000000LL);
      I lo = 0, hi = 0;
      if constexpr (N == K + 1) {
        for (int i = 0; i < N - 1; i++) {
          lo += min(I(0), b[i] * 6);
          hi += max(I(0), b[i] * 6);
        }
        return lo < b[N - 1] && hi > b[N - 1];
      } else {
        for (auto t : b) {
          lo += min(I(0), t);
          hi += max(I(0), t);
        }
        return lo < 0 && hi > 0;
      }
    };
    for (int j = 0; j < N; j++)
      if (r[j][j])
        elim(b, r[j], j);
    int k = 0;
    while (k < N && !b[k])
      k++;
    if (k == N)
      return true;
    if (!valid(b))
      return false;
    if (b[k] < 0)
      for (I &t : b)
        t = -t;
    norm(b);
    for (int j = 0; j < N; j++)
      if (r[j][j] && r[j][k]) {
        elim(r[j], b, k);
        if (!valid(r[j]))
          return false;
      }
    r[k] = b;
    return true;
  }
};

// Each boundary occurrence in an unfilled disk knows its side facing the
// preceding neighbor and the number g of true corners still inside this disk.
// Counts b,h refer only to vertices still to be inserted inside the disk.
struct V {
  int v = 0, p = 0, g = 0;
}; // side to previous neighbor, turns available
struct Disk {
  int n = 0, b = 0, h = 0;
  V a[NP];
  void push(V v) {
    assert(n < NP);
    a[n++] = v;
  }
  int index(int t) const { return (t + n) % n; }
  V at(int t) const { return a[index(t)]; }
};

// Each contact has two endpoint slots. An unknown endpoint is -1, a stop
// is 0. For a continuation, abs(slot)-1 is the next contact index and
// the sign tells which bank carries its old whole side through the junction.
// The first four edges belong to the outside cycle and use neither slot.
struct Edge {
  int a = 0, b = 0;
  int flat[2] = {-1, -1};
}; // length labels, T contacts
// A fan lists vertices x with incoming side labels p. A true corner
// advances by the sign of the reading. At t the tile contributes a straight angle.
struct Fan {
  int m = 0, x[NP]{}, p[NP]{}, t = -1;
};

// The first appearance of a tile fixes its number and blue reading.
// The systems ang and len contain equations already forced by the patch.
struct State {
  int nB = 0, nH = 0, dir[7] = {}, used = 0; // used=J+2E
  int adj[NP][NP] = {};                      // positive=contact, negative=blocked by a point
  Edge edge[31]{};
  int m = 0;
  Sys<K + 1> ang;
  Sys<L> len;
  int add(int x, int y, int a, int b) {
    assert(m < 30 && x != y && !adj[x][y]);
    int j = ++m;
    edge[m] = {lenid(x, a), lenid(y, b)};
    adj[x][y] = adj[y][x] = j;
    return j;
  }
  int shift(int i, int p, int d) const {
    return (p + (i < B ? dir[i] : 1) * d + sides(i)) % sides(i);
  }
  int angle(int i, int p) const { return i >= B ? -1 : (dir[i] > 0 ? p : (p + K - 1) % K); }
  // Start at a stop. A positive skip counts just the positive bank on
  // the next contact, a negative skip just the negative bank. If an endpoint
  // is still unknown the whole equality is postponed.
  bool check(int a) {
    int i = a;
    Row<L> sum{};
    int skip = 0;
    int st = edge[i].flat[0] == 0 ? 0 : 1;
    for (int j = 0, prev = -1;; j++) {
      assert(j < 30);
      assert(i >= 5);
      Edge &e = edge[i];
      if (skip >= 0)
        sum[st ? e.b : e.a]++;
      if (skip <= 0)
        sum[st ? e.a : e.b]--;
      int to = e.flat[1 - st];
      if (to == -1)
        return true;
      if (!to)
        break;
      skip = to > 0 ? 1 : -1;
      prev = i;
      i = abs(to) - 1;
      int x = edge[i].flat[0];
      st = abs(x) == prev + 1 ? 0 : 1;
      assert(abs(edge[i].flat[st]) == prev + 1);
    }
    return len.add(sum);
  }
};
long long reports = 0, tries = 0, splitid = 0;
int groups = 1, group = 0;
bool seven() { return K == 4 && B == 7 && H == 1; }
bool first_yellow = false;
int first_count = 0;
Fan fans[24];
Disk stackD[36];
void show(const State &s, int n) {
  ++reports;
  cout << "solution " << n << " ";
  for (int i = 0; i < B; ++i)
    cout << s.dir[i] << ",";
  cout << "\n";
  for (int i = 0; i < n; i++) {
    const auto &f = fans[i];
    for (int j = 0; j < f.m; j++)
      cout << f.x[j] << "." << f.p[j] << (f.t == j ? "*" : "") << " ";
    cout << "\n";
  }
  for (auto v : s.ang.r)
    if (any_of(v.begin(), v.end(), [](I x) { return x; })) {
      cout << "a";
      for (auto x : v)
        cout << " " << x;
      cout << "\n";
    }
  for (auto v : s.len.r)
    if (any_of(v.begin(), v.end(), [](I x) { return x; })) {
      cout << "l";
      for (int j = 0; j < K + H; j++)
        cout << " " << v[j];
      cout << " " << v[L - 1] << "\n";
    }
}
void solve(const State &, int, int);

// Necessary capacity and triangulation bounds for one unfilled disk.
bool fits(const State &s, const Disk &d, int b, int h) {
  int n = d.n, N = n + b + h - 1;
  if ((b && N < K) || (h && N < 3))
    return false;
  int need = 0, walls = 0;
  for (int i = 0; i < n; i++) {
    auto v = d.a[i];
    walls += (v.v >= W);
    need += max(1, v.g);
    if (v.g > 1) {
      int count = 1 + b + h;
      for (int j = 0; j < n; j++)
        if (j != i && !s.adj[v.v][d.a[j].v])
          count++;
      if (count < v.g)
        return false;
    }
  }
  if (h && N - max(0, walls - 1) < 3)
    return false;
  return need + K * b + 3 * h <= 6 * (b + h) + 3 * n - 6;
}

// Fill one face alongside an oriented boundary edge. The old[] entries
// increase in boundary order and -1 marks a new vertex. Children are the
// disks between the new face and the skipped boundary arcs.
struct Step {
  const State &pre;
  Disk d;
  int depth, base;
  int v[NP]{}, old[NP]{}, m = 0, nb = 0, nh = 0, nw = 0;
  State comb{};
  int prev[NP]{}, next[NP]{}, left[NP]{}, gg[NP]{}, t = -1;
  bool linked[NP]{};
  Disk sons[NP]{};
  int ns = 0;
  // Distribute unused vertices of both colors among all child disks.
  void allocate(const State &s, int i, int b, int h) {
    if (i == ns) {
      if (b || h)
        return;
      int nt = base + ns;
      assert(nt < 36);
      for (int j = 0; j < ns; j++)
        stackD[base + j] = sons[j];
      solve(s, nt, depth + 1);
      return;
    }
    Disk &g = sons[i];
    for (int a = (i + 1 == ns ? b : 0); a <= b; a++)
      for (int c = (i + 1 == ns ? h : 0); c <= h; c++) {
        if (fits(s, g, a, c)) {
          g.b = a;
          g.h = c;
          allocate(s, i + 1, b - a, h - c);
        }
      }
  }
  // A child traverses the old arc forward, then the new chain backward.
  void after(const State &s) {
    ns = 0;
    for (int i = 0; i < m; i++)
      if (old[i] >= 0) {
        int j = i + 1;
        while (j < m && old[j] < 0)
          j++;
        int jj = j % m, end = j == m ? d.n : old[j];
        if (!linked[i] || j != i + 1) {
          Disk &g = sons[ns++];
          g.n = 0;
          g.push({v[i], next[i], gg[i] - left[i]});
          for (int z = old[i] + 1; z < end; z++)
            g.push(d.a[z]);
          g.push({v[jj], d.at(end).p, left[jj]});
          for (int z = j - 1; z > i; z--)
            g.push({v[z], next[z], gg[z]});
          assert(g.n >= 3);
        }
      }
    allocate(s, 0, d.b - nb, d.h - nh);
  }
  // Record each contact once, attach its endpoint data on both visits,
  // and impose equalities as soon as a whole chain becomes available.
  void finish(const State &state, Row<K + 1> a) {
    State s = state;
    if (!s.ang.add(a))
      return;
    Fan &f = fans[depth];
    f.m = m;
    f.t = t;
    int edges[NP]{};
    for (int i = 0; i < m; i++) {
      int j = (i + 1) % m;
      f.x[i] = v[i];
      f.p[i] = prev[i];
      if (linked[i]) {
        edges[i] = s.adj[v[i]][v[j]];
        const auto &e = s.edge[edges[i]];
        assert(e.a == lenid(v[j], prev[j]) && e.b == lenid(v[i], next[i]));
      } else
        edges[i] = s.add(v[i], v[j], next[i], prev[j]);
    }
    // Nonneighboring pieces in this fan meet only at its point.
    for (int i = 0; i < m; i++)
      for (int j = i + 2; j < m; j++)
        if (i || j + 1 < m)
          s.adj[v[i]][v[j]] = s.adj[v[j]][v[i]] = -1;
    for (int i = 0; i < m; i++) {
      int j = (i + 1) % m;
      bool fi = i == t || (nw == 1 && v[i] >= W), fj = j == t || (nw == 1 && v[j] >= W);
      int to = fi ? edges[(i + m - 1) % m] + 1 : fj ? -edges[(i + 1) % m] - 1 : 0;
      // Skip the four auxiliary edges between walls.
      if (v[i] >= W && v[j] >= W)
        continue;
      auto &e = s.edge[edges[i]];
      e.flat[linked[i] ? 1 : 0] = to;
      // At a T the two incidence chains use the same side with opposite
      // sign, already guaranteed by the CCW order in the fan.
    }
    for (int i = 0; i < m; i++) {
      int j = (i + 1) % m;
      if (!linked[i] || (v[i] >= W && v[j] >= W))
        continue;
      auto &e = s.edge[edges[i]];
      if (e.flat[0] == 0 || e.flat[1] == 0)
        if (!s.check(edges[i]))
          return;
    }

    after(s);
  }
  // For old vertices split the remaining turns between the two sides of
  // this fan. For new blue vertices choose a reading and an initial side.
  // The very first blue fixes both by definition of the prototype.
  void orient(int i, State &s, Row<K + 1> a) {
    if (i == m) {
      finish(s, a);
      return;
    }
    int x = v[i], k = sides(x), consume = (x < W && i != t);
    bool was = old[i] >= 0;
    int rem = gg[i] = (was ? d.a[old[i]].g : k) - consume;
    bool ll = linked[(i + m - 1) % m], rr = linked[i];
    if (rem < 0 || (ll && rr && rem))
      return;
    int from = was ? d.a[old[i]].p : 0;
    auto take = [&](int p, int l) {
      prev[i] = p;
      left[i] = l;
      next[i] = s.shift(x, p, consume);
      auto r = a;
      if (consume) {
        if (x < B)
          r[s.angle(x, p)]++;
        else
          r[K] -= 2;
      }
      if (r[K] < 0)
        return;
      orient(i + 1, s, r);
    };
    if (was) {
      for (int l = rr ? rem : 0; l <= (ll ? 0 : rem); l++) {
        int p = s.shift(x, from, l);
        take(p, l);
      }
    } else if (x >= B)
      take(0, 0);
    else
      for (int sign : {1, -1}) {
        if (!x && sign < 0)
          break;
        s.dir[x] = sign;
        for (int p = 0; p < (x ? K : 1); p++)
          take(p, 0);
      }
  }
  // Test a closed cycle of the current length, including each possible
  // passing tile in a wall-free fan. Costs are J+2E from the paper.
  void eval() {
    if (m < 3 || nw > 2)
      return;

    if (nw == 2 && seven()) {
      // A rotation of the square lets the root corner contain yellow
      // if any corner does. Among corners of this status, maximize m.
      bool yellow = false;
      for (int i = 0; i < m; i++)
        if (v[i] >= B && v[i] < W)
          yellow = true;
      if (!depth) {
        first_yellow = yellow;
        first_count = m;
      } else if (yellow > first_yellow || (yellow == first_yellow && m > first_count))
        return;
    }
    if (nw == 2) {
      bool wall = false;
      for (int i = 0; i < m; i++)
        if (v[i] >= W && v[(i + 1) % m] >= W)
          wall = true;
      if (!wall)
        return;
    }
    for (int i = 0; i < m; i++) {
      int j = (i + 1) % m;
      linked[i] = old[i] >= 0 && old[j] == (old[i] + 1) % d.n;
      int cur = pre.adj[v[i]][v[j]];
      if (linked[i] ? cur <= 0 : cur != 0)
        return;
      if (!linked[i] && v[i] >= W && v[j] >= W)
        return;
      for (int j = i + 2; j < m; j++)
        if ((i || j + 1 < m) && pre.adj[v[i]][v[j]])
          return;
    }
    for (int flat = -1; flat < (nw ? 0 : m); flat++) {
      t = flat;

      int du = 2 * (m - 3) + (nw == 1 || t >= 0);
      if (pre.used + du > charge)
        continue;
      if (nw == 0 && t >= 0 && m == 3 && v[(t + 1) % m] >= B && v[(t + 2) % m] >= B)
        continue;
      if ((d.b - nb + d.h - nh) && all_of(linked, linked + m, [](bool b) { return b; }))
        continue;
      for (int i = 0; i < m; i++)
        if (old[i] >= 0) {
          int r = d.a[old[i]].g - (v[i] < W && i != t);
          if (r < 0 || (r && linked[i] && linked[(i + m - 1) % m]))
            goto no;
        }
      {
        comb = pre;
        comb.used += du;
        comb.nB += nb;
        comb.nH += nh;
        Row<K + 1> a{};
        a[K] = nw == 2 ? 3 : (nw || t >= 0 ? 6 : 12);
        orient(0, comb, a);
      }
    no:;
    }
  }

  // Close now or insert a later old vertex, a new blue or a new yellow.
  void extend(int start) {
    if (m >= 3)
      eval();
    if (pre.used + 2 * (m + 1 - 3) + (nw == 1 && start >= d.n) > charge)
      return;
    for (int j = start; j < d.n; j++) {
      int x = d.a[j].v;
      if (nw + (x >= W) > 2)
        continue;
      if (pre.adj[v[m - 1]][x] && old[m - 1] != j - 1)
        continue;
      if (x >= W && nw == 1 && !(old[m - 1] == j - 1 && v[m - 1] >= W) &&
          !(j == d.n - 1 && v[0] >= W))
        continue;
      bool good = true;
      for (int z = 1; z < m - 1; z++)
        if (pre.adj[v[z]][x])
          good = false;
      if (!good)
        continue;
      v[m] = x;
      old[m++] = j;
      nw += x >= W;
      extend(j + 1);
      m--;
      nw -= x >= W;
    }
    if (nb < d.b) {
      v[m] = pre.nB + nb++;
      old[m++] = -1;
      extend(start);
      m--;
      nb--;
    }
    if (nh < d.h) {
      v[m] = B + pre.nH + nh++;
      old[m++] = -1;
      extend(start);
      m--;
      nh--;
    }
  }
  // Scoring determines only the edge to expose first. Every completion
  // has an incident face at that edge.
  void run() {
    int best = -1, score = -1000;
    for (int i = 0; i < d.n; i++) {
      auto a = d.a[i], b = d.at(i + 1);
      int s = (a.v >= W ? 4 : 0) + (b.v >= W ? 5 : 0) + (a.g == 0) + (b.g == 0);
      if (s > score)
        best = i, score = s;
    }
    rotate(d.a, d.a + best, d.a + d.n);
    v[0] = d.a[0].v;
    v[1] = d.a[1].v;
    nw = (v[0] >= W) + (v[1] >= W);
    old[0] = 0;
    old[1] = 1;
    m = 2;
    extend(2);
  }
};

// Disk stack entries below nt survive recursive calls. Before trying
// another choice, restore the disk removed at this level.
void solve(const State &s, int nt, int dep) {
  // Shards share all nodes above depth four. Count those nodes only once.
  if (dep == 4 && (splitid++ % groups) != group)
    return;
  if (dep >= 4 || group == 0)
    ++tries;
  if (!nt) {
    assert(s.nB == B && s.nH == H && s.used == charge);
    State t = s;
    for (int i = 5; i <= t.m; i++) {
      auto &e = t.edge[i];
      if (!e.flat[0] || !e.flat[1])
        if (!t.check(i))
          return;
    }
    show(t, dep);
    return;
  }
  Disk save = stackD[nt - 1];
  Step st{s, save, dep, nt - 1};
  st.run();
  stackD[nt - 1] = save;
}

int main(int argc, char **argv) {
  if (argc != 3 && argc != 5)
    return 1;
  if (argc == 5) {
    groups = stoi(argv[3]);
    group = stoi(argv[4]);
    if (groups < 1 || group < 0 || group >= groups)
      return 1;
  }
  B = stoi(argv[1]);
  H = stoi(argv[2]);
  W = B + H;
  if (B < 2 || H < 1 || W > 8 || K < 3 || K > 11)
    return 2;
  charge = B * (6 - K) + 3 * H - 2;
  ios::sync_with_stdio(false);
  State s;
  Row<K + 1> P{};
  P.fill(1);
  P[K] = 6 * (K - 2);
  s.ang.add(P);

  Disk &d = stackD[0];
  d.b = B;
  d.h = H;
  for (int i = 0; i < 4; i++) {
    s.add(W + i, W + (i + 1) % 4, 0, 0);
    d.push({W + i, 0, 0});
  }
  solve(s, 1, 0);
  cerr << "done " << tries << " leaves=" << reports << "\n";
}
