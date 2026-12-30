// One full turn is 1. The final unknown t is 1/n, over all odd n >= 5.
#include <bits/stdc++.h>
#include <cassert>
#ifdef NDEBUG
#error Keep assertions enabled.
#endif
using namespace std;
// K counts the tile corners, D counts all the unknowns.
#ifndef DIMENSION
#define DIMENSION 4
#endif
constexpr int K = DIMENSION, D = K + 1;
using I = long long;
using B = __int128;
using V = array<I, D + 1>;
constexpr int lower = 5;
I checked(B x) {
  assert(-B(LLONG_MAX) <= x && x <= LLONG_MAX);
  return I(x);
}
template <class L> L safeabs(L v) { return v < 0 ? -v : v; }
template <class L> L gcd0(L a, L b) {
  while (b) {
    L t = a % b;
    a = b;
    b = t;
  }
  return safeabs(a);
}
template <class L> V primitive(const array<L, D + 1> &a) {
  L d = 0;
  for (auto x : a)
    d = gcd0(d, x);
  if (!d)
    return {};
  for (auto x : a)
    if (x) {
      if (x < 0)
        d = -d;
      break;
    }
  V v{};
  for (int i = 0; i <= D; i++)
    v[i] = checked(a[i] / d);
  return v;
}
int pivot(const V &x) {
  int i = 0;
  while (i <= D && !x[i])
    i++;
  return i;
}
V eliminate(const V &x, const V &y, int j) {
  if (!x[j])
    return x;
  array<B, D + 1> a{};
  for (int i = 0; i <= D; i++)
    a[i] = B(x[i]) * y[j] - B(y[i]) * x[j];
  return primitive(a);
}
// Reduced rational row space with primitive, positive-leading rows.
// Index D denotes the right side, index K the coefficient of t.
struct Space {
  array<V, D> m{};
  int r = 0;
  // Return -1 for inconsistency, 0 for dependence, 1 for a rank increase.
  int add(V v) {
    for (int i = 0; i < r; i++)
      v = eliminate(v, m[i], pivot(m[i]));
    int j = pivot(v);
    if (j == D)
      return -1;
    if (j > D)
      return 0;
    int t = 0;
    while (t < r && pivot(m[t]) < j) {
      m[t] = eliminate(m[t], v, j);
      t++;
    }
    for (int l = r; l > t; l--)
      m[l] = m[l - 1];
    m[t] = primitive(v);
    r++;
    return 1;
  }
  V point() const {
    assert(r == D);
    V x{};
    x[D] = 1;
    for (int i = 0; i < D; i++)
      x[D] = checked(B(x[D] / gcd0(x[D], m[i][i])) * m[i][i]);
    for (int i = 0; i < D; i++)
      x[i] = checked(B(x[D] / m[i][i]) * m[i][D]);
    return x;
  }
};
vector<V> walls;
bool inside(const V &x) {
  if (x[0] < 0 || 4 * B(x[1]) > x[D] || 2 * B(x[K - 1]) > x[D] || x[K] < 0 ||
      B(lower) * x[K] > x[D])
    return false;
  for (int j = 1; j < K; j++)
    if (x[j - 1] > x[j])
      return false;
  return true;
}
// Enumerate a full independent set of active bounding walls at each vertex.
void vertices(const Space &s, int lo, set<V> &vs) {
  if (s.r == D) {
    V x = s.point();
    if (inside(x))
      vs.insert(x);
    return;
  }
  for (int j = lo; j <= int(walls.size()) - D + s.r; j++) {
    Space q = s;
    if (q.add(walls[j]) == 1)
      vertices(q, j + 1, vs);
  }
}
// Choose a positive first coordinate, interpolating up to t=1/m if necessary.
// No feasible reciprocal odd order in this space exceeds the test value.
V testpoint(const set<V> &vs) {
  auto best = [&](int j, int k) {
    return *max_element(vs.begin(), vs.end(), [&](const V &x, const V &y) {
      B h = B(x[j]) * y[D] - B(y[j]) * x[D];
      return h ? h < 0 : B(x[k]) * y[D] < B(y[k]) * x[D];
    });
  };
  V x = best(0, K), y = best(K, 0);
  if (!x[0] || !y[K])
    return {};
  I m = checked((B(y[D]) + y[K] - 1) / y[K]);
  if (!(m % 2))
    m++;
  if (B(m) * y[K] == y[D] && !y[0])
    m += 2;
  if (all_of(vs.begin(), vs.end(),
             [&](const V &v) { return B(m) * v[K] > v[D]; }))
    return {};
  B a = B(m) * y[K] - y[D], b = B(x[D]) - B(m) * x[K];
  if (b <= 0)
    return x;
  assert(a >= 0 && (a || y[0]));
  array<B, D + 1> v{};
  for (int i = 0; i <= D; i++)
    v[i] = B(x[i]) * a + B(y[i]) * b;
  return primitive(v);
}
// For a vertex row a*(p.v-h*t)=b store a, b, and the minimum sum of p.
// h=1 for the last two row types.
constexpr I types[5][3] = {
    {1, 1, 3}, {2, 1, 2}, {4, 1, 1}, {2, 1, 2}, {1, 0, 1}};
struct Record {
  int id;
  V row;
};
// Enumerate all p >= 0 on the nonpositive side of the test residual.
// left is the remaining budget in common-denominator units.
template <class F>
void walk(int j, const V &x, V &p, I left, I need, F &visitor) {
  if (!j) {
    if (need <= 0)
      visitor(p);
    return;
  }
  for (p[j - 1] = 0; left >= 0; p[j - 1]++, left -= x[j - 1])
    walk(j - 1, x, p, left, need - p[j - 1], visitor);
}
set<array<V, D>> seen;
map<I, I> counts;
I stats[D + 1][3] = {};
// Visit each row space once. At a fixed admissible reciprocal order, emit
// the reduced angle equations and all vertex rows implied by the space.
void solve(const Space &s) {
  if (!seen.insert(s.m).second)
    return;
  // If t is fixed, its reduced equation is the last row.
  stats[s.r][0]++;
  I n = 0;
  if (pivot(s.m[s.r - 1]) == K) {
    auto &v = s.m[s.r - 1];
    if (v[D] != 1 || v[K] < lower || !(v[K] % 2))
      return;
    n = v[K];
  }
  set<V> vs;
  vertices(s, 0, vs);
  if (vs.empty())
    return;
  if (all_of(vs.begin(), vs.end(),
             [](const V &x) { return 2 * B(x[K - 1]) == x[D]; }))
    return;
  V x = testpoint(vs);
  if (!x[0] || !x[K])
    return;
  stats[s.r][1]++;
  vector<Record> rows;
  int flags = 0;
  for (int j = 0; j < 5; j++) {
    auto [a, b, need] = types[j];
    I h = j >= 3;
    auto visitor = [&](const V &p) {
      V r{};
      for (int i = 0; i < K; i++)
        r[i] = checked(B(p[i]) * a);
      r[K] = -a * h;
      r[D] = b;
      bool reaches = false;
      for (auto &v : vs) {
        B t = -B(b) * v[D];
        for (int i = 0; i < D; i++)
          t += B(r[i]) * v[i];
        if (t >= 0) {
          reaches = true;
          break;
        }
      }
      if (!reaches)
        return;
      // The row has both a nonpositive test value and a nonnegative vertex.
      // A new independent equation raises the rank.
      Space q = s;
      int code = q.add(r);
      if (code == 1)
        solve(q);
      else if (!code && n) {
        flags |= 1 << j;
        rows.push_back({j, p});
      }
    };
    V p{};
    walk(K, x, p, checked(B(x[D]) * b / a + B(x[K]) * h), need, visitor);
  }
  if ((flags & 4) && (flags & 24)) {
    assert(n);
    counts[n]++;
    stats[s.r][2]++;
    cout << n << " " << s.r - 1;
    for (int l = 0; l < s.r - 1; l++) {
      assert(s.m[l][K] == 0);
      for (int j = 0; j <= D; j++)
        if (j != K)
          cout << " " << s.m[l][j];
    }
    cout << " |";
    for (auto &u : rows) {
      cout << " " << u.id;
      for (int j = 0; j < K; j++)
        cout << " " << u.row[j];
    }
    cout << "\n";
  }
}
int main() {
  static_assert(3 <= K && K <= 5);
  for (int j = 0; j < K; j++) {
    V r{};
    r[j] = 1;
    if (j)
      r[j - 1] = -1;
    walls.push_back(r);
  }
  V v{};
  v[K - 1] = 2;
  v[D] = 1;
  walls.push_back(v);
  v = {};
  v[1] = 4;
  v[D] = 1;
  walls.push_back(v);
  v = {};
  v[K] = 1;
  walls.push_back(v);
  v[K] = lower;
  v[D] = 1;
  walls.push_back(v);
  v = {};
  for (int i = 0; i < K; i++)
    v[i] = 2;
  v[D] = K - 2;
  Space s;
  s.add(v);
  solve(s);
  for (int i = 1; i <= D; i++)
    cerr << i << " spaces=" << stats[i][0] << " feasible=" << stats[i][1]
         << " output=" << stats[i][2] << "\n";
  cerr << "counts:";
  for (auto [m, c] : counts)
    cerr << " " << m << ":" << c;
  cerr << "\n";
}
