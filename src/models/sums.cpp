// Finite sums on compressed synthetic data. No allocation or packet interface.
#include <pybind11/numpy.h>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <stdexcept>
#include <vector>

namespace py = pybind11;
template <typename T>
using Vec = py::array_t<T, py::array::c_style | py::array::forcecast>;

constexpr int K = 1 << 16;
struct Orders {
  int count, b;
  const int *data;
  explicit Orders(const Vec<int> &orders) {
    if (orders.ndim() != 2 || orders.shape(0) < 1 || orders.shape(1) < 2 ||
        orders.shape(1) > 16 || K % orders.shape(1))
      throw std::invalid_argument("need rows of block permutations");
    count = orders.shape(0);
    b = orders.shape(1);
    data = orders.data();
    for (int i = 0; i < count; ++i) {
      int mask = 0;
      for (int j = 0; j < b; ++j) {
        int v = data[i * b + j];
        if (v < 0 || v >= b || mask & (1 << v))
          throw std::invalid_argument("invalid permutation");
        mask |= 1 << v;
      }
    }
  }
};

struct Pair {
  double fixed = 0, fresh = 0;
};
struct Score {
  double mass = 0, hit = 0, entropy = 0;
  void add(double sum, double best, double bits) {
    mass += sum;
    hit += best;
    if (sum > 0)
      entropy += sum * std::log2(sum) - bits;
  }
};
struct Prefix {
  int phase, used, next;
  double probability;
};

Vec<double> stationary(Vec<int> order, Vec<double> shared, Vec<double> step) {
  Orders family(order);
  if (shared.ndim() != 1 || step.ndim() != 1 || step.size() != shared.size() ||
      step.size() < 4 || step.size() > K / 2)
    throw std::invalid_argument("bad support");
  int b = family.b, limit = step.size() - 1;
  int width = limit + 3 * b; // signed increment plus b, injective below K
  const double *f = shared.data(), *g = step.data();
  for (int i = 0; i <= limit; ++i)
    if (!(0 <= f[i] && f[i] <= 1 && 0 <= g[i] && g[i] <= 1))
      throw std::invalid_argument("invalid probability");
  Vec<double> output({family.count, 6});
  std::vector<int> heads(width * width), nonempty;
  std::vector<Prefix> prefixes;
  std::vector<Pair> row(width);
  std::vector<int> label(b * (limit + 1));
  for (int r = 0; r < family.count; r++) {
    const int *pi = family.data + r * b;
    auto at = [&](int s, int d) -> int & { return label[s * (limit + 1) + d]; };
    for (int s = 0; s < b; s++)
      for (int d = 1; d <= limit; d++)
        at(s, d) = b + (s + d) / b * b + pi[(s + d) % b] - pi[s];
    std::fill(heads.begin(), heads.end(), -1);
    nonempty.clear();
    prefixes.clear();
    // Integrate over all latent prefixes sharing the two *observed*
    // differences.
    for (int s = 0; s < b; s++)
      for (int d = 1; d <= limit - 2; d++) {
        int next = (s + d) % b;
        for (int e = 1; e <= limit - 1 - d; e++) {
          int h = at(s, d) * width + at(next, e);
          if (heads[h] < 0)
            nonempty.push_back(h);
          prefixes.push_back({(next + e) % b, d + e, heads[h], g[d] * g[e]});
          heads[h] = int(prefixes.size()) - 1;
        }
      }
    Score fixed, fresh;
    for (int h : nonempty) {
      std::fill(row.begin(), row.end(), Pair{});
      for (int i = heads[h]; i >= 0; i = prefixes[i].next) {
        const auto &a = prefixes[i];
        for (int j = 1; j <= limit - a.used; j++) {
          auto &cell = row[at(a.phase, j)];
          cell.fixed += f[a.used + j];
          cell.fresh += a.probability * g[j];
        }
      }
      Pair sum, best, logsum;
      for (const auto &v : row) {
        if (v.fixed > 0) {
          sum.fixed += v.fixed;
          best.fixed = std::max(best.fixed, v.fixed);
          logsum.fixed += v.fixed * std::log2(v.fixed);
        }
        if (v.fresh > 0) {
          sum.fresh += v.fresh;
          best.fresh = std::max(best.fresh, v.fresh);
          logsum.fresh += v.fresh * std::log2(v.fresh);
        }
      }
      fixed.add(sum.fixed, best.fixed, logsum.fixed);
      fresh.add(sum.fresh, best.fresh, logsum.fresh);
    }
    double *p = output.mutable_data() + r * 6;
    for (auto score : {fixed, fresh}) {
      *p++ = score.mass / b;
      *p++ = score.hit / b;
      *p++ = score.entropy / b;
    }
  }
  return output;
}

#include "paired.hpp"
PYBIND11_MODULE(_sums, m) {
  m.def("stationary", &stationary);
  m.def("paired", &paired::scores);
}
