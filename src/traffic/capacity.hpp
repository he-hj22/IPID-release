#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <stdexcept>
#include <vector>

namespace capacity {
using Count = int64_t;
struct Score {
  Count hits = 0, pairs = 0, max_prior = 0, shorter = 0;
  void add(Count prior, Count short_prior) {
    hits += prior > 0;
    pairs += prior;
    max_prior = std::max(max_prior, prior);
    shorter += short_prior > 0;
  }
};
struct Row {
  Count n = 0, peak = 0, grid = 0, grid_pairs = 0, floor = 0, dual = 0,
        witnesses = 0;
  Score rr, greedy, balanced;
  void cell(Count m, Count space) {
    grid += std::max<Count>(0, m - space);
    const auto q = m / space;
    grid_pairs += space * q * (q - 1) / 2 + (m % space) * q;
  }
};

// The input is one key, split at idle gaps longer than the window.
// Bounds concern distinct times only; never silently order simultaneous
// packets.
inline void segment(const double *t, const uint32_t *index, Count n,
                    double window, Count space, double fraction, Row &row,
                    uint8_t *rr_flag, std::vector<Count> &cost,
                    std::vector<Count> &left) {
  cost.resize(n);
  left.resize(n);
  auto at = [&](Count i) { return t[index[i]]; };
  Count peak = 0, run = 0, start = 0;
  auto bin = std::floor(at(0) / window);
  for (Count j = 0, i = 0, s = 0; j < n; ++j) {
    if (j && at(j) <= at(j - 1))
      throw std::invalid_argument("capacity requires distinct per-key times");
    auto cell = std::floor(at(j) / window);
    if (cell != bin) {
      row.cell(j - start, space);
      start = j;
      bin = cell;
    }
    while (at(i) < at(j) - window)
      ++i;
    while (at(s) < at(j) - window * fraction)
      ++s;
    peak = std::max(peak, j - i + 1);
    left[j] = i;
    Count prior = j ? cost[j - 1] : 0;
    // All clean events strictly after i in this window require distinct
    // colours different from i. Charge only positions (i,j] to avoid overlap.
    cost[j] = i == j ? prior : std::max(prior, cost[i] + j - i + 1 - space);
    if (cost[j] == prior)
      run = j;
    row.greedy.add(j - std::max(i, run), j - std::max(s, run));
    row.rr.add((j - i) / space, (j - s) / space);
    rr_flag[index[j]] = (j - i) >= space;
  }
  row.cell(n - start, space);
  row.floor += cost.back();
  row.n += n;
  row.peak = std::max(row.peak, peak);
  // Disjoint charges give a matching certificate, with no colour assignment.
  for (Count j = n - 1; j > 0;) {
    if (cost[j] == cost[j - 1]) {
      --j;
      continue;
    }
    row.dual += j - left[j] + 1 - space;
    ++row.witnesses;
    j = left[j];
  }
  // An offline upper witness with evenly sized runs. Every return to a
  // previous run is at least peak positions later, hence out of window.
  Count span =
      space == 1
          ? n
          : std::max(space, ((peak - 1) * space + space - 2) / (space - 1));
  run = 0;
  Count last = -1;
  for (Count j = 0, s = 0; j < n; ++j) {
    while (at(s) < at(j) - window * fraction)
      ++s;
    Count label = ((j % span + 1) * space - 1) / span;
    if (label != last)
      run = j;
    row.balanced.add(j - std::max(left[j], run), j - std::max(s, run));
    last = label;
  }
}
inline std::vector<Row> evaluate(size_t n, const double *t,
                                 const uint32_t *keys, double window,
                                 Count space, double fraction,
                                 uint8_t *rr_flag) {
  if (!(window > 0) || !std::isfinite(window) ||
      !(0 < fraction && fraction <= 1) || space < 1 || space > 65536 ||
      n > INT32_MAX)
    throw std::invalid_argument("invalid capacity parameters");
  if (!n)
    return {};
  size_t m = size_t(*std::max_element(keys, keys + n)) + 1;
  std::vector<uint32_t> offsets(m + 1), index(n);
  for (size_t j = 0; j < n; j++)
    ++offsets[keys[j] + 1];
  for (size_t k = 0; k < m; k++)
    offsets[k + 1] += offsets[k];
  auto cursor = offsets;
  for (size_t j = 0; j < n; j++)
    index[cursor[keys[j]]++] = j;
  std::vector<Row> result(m);
  std::vector<Count> cost, left;
  for (size_t k = 0; k < m; k++) {
    uint32_t begin = offsets[k], end = offsets[k + 1];
    while (begin < end) {
      auto j = begin + 1;
      while (j < end && t[index[j - 1]] >= t[index[j]] - window)
        ++j;
      segment(t, index.data() + begin, j - begin, window, space, fraction,
              result[k], rr_flag, cost, left);
      begin = j;
    }
    auto &r = result[k];
    if (r.floor != r.dual || r.floor != r.greedy.hits || r.grid > r.floor ||
        r.floor > r.balanced.hits || r.floor > r.rr.hits ||
        r.grid_pairs > r.balanced.pairs)
      throw std::logic_error("inconsistent capacity certificate");
  }
  return result;
}
} // namespace capacity
