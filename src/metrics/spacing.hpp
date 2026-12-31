#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <deque>
#include <stdexcept>
#include <vector>

namespace spacing {
struct Evaluation {
  int64_t hits = 0, pairs = 0, max_prior = 0, protected_hits = 0;
  int64_t blocked_at = -1;
};

// The input contains only one key. A position enters the eligible pool
// exactly once, before which the same label cannot have been reused.
// Among expired labels any order suffices. If a hit is necessary, take
// the most recent eligible position, leaving older labels to expire.
inline Evaluation minimum(size_t n, const double *t, int64_t space,
                          double window, double gap, double audit,
                          uint16_t *label) {
  if (space < 1 || space > 65536 || n > INT32_MAX || !std::isfinite(window) ||
      !(window > 0) || !(gap >= 0 && gap <= window) ||
      !(audit > 0 && audit <= window))
    throw std::invalid_argument("invalid spacing parameters");
  for (size_t j = 0; j < n; ++j)
    if (!std::isfinite(t[j]) || t[j] < 0 || (j && t[j - 1] >= t[j]))
      throw std::invalid_argument(
          "require strictly increasing single-key times");
  std::deque<int32_t> pool;
  std::vector<int32_t> active(space), latest(space, -1);
  Evaluation out;
  int32_t cursor = 0, left = 0;
  for (int32_t j = 0; j < int32_t(n); ++j) {
    while (cursor < j && t[cursor] < t[j] - gap)
      pool.push_back(cursor++);
    while (left < j && t[left] < t[j] - window)
      --active[label[left++]];
    if (j < space) {
      label[j] = j;
    } else if (pool.empty()) {
      out.blocked_at = j;
      return out;
    } else {
      bool expired = t[pool.front()] < t[j] - window;
      auto i = expired ? pool.front() : pool.back();
      if (expired)
        pool.pop_front();
      else
        pool.pop_back();
      label[j] = label[i];
      if (latest[label[j]] != i || !(t[i] < t[j] - gap))
        throw std::logic_error("stale or ineligible predecessor");
      out.protected_hits += t[i] >= t[j] - audit;
    }
    int64_t matches = active[label[j]]++;
    out.hits += matches > 0;
    out.pairs += matches;
    out.max_prior = std::max(out.max_prior, matches);
    latest[label[j]] = j;
  }
  return out;
}
} // namespace spacing
