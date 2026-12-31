#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace accounting {
struct Summary {
  uint64_t simultaneous_pairs = 0;
  int64_t exposed_labels = 0, repeated_labels = 0;
  int64_t largest_exposure = 0;
  double min_gap = std::numeric_limits<double>::infinity();
};

// Sorting by two stable counting passes is independent of history.hpp's
// streaming hash. Each equal-time run skips all its own members for the main
// score. Guards include simultaneous assignments and retain original order.
template <typename Time>
Summary scan(size_t n, const Time *t, const uint32_t *key, const uint16_t *id,
             Time window, Time guard, Time target, uint32_t *prior,
             uint8_t *protection) {
  if (n > INT32_MAX || !(guard > 0 && guard <= target && target <= window) ||
      !std::isfinite(window))
    throw std::invalid_argument("bad measurement");
  Summary result;
  if (!n)
    return result;
  const uint32_t top = *std::max_element(key, key + n);
  if (top > 10000000)
    throw std::invalid_argument("use compact key classes");
  std::vector<uint32_t> by_id(n), order(n),
      counts(std::max(top + 1, UINT16_MAX + 1u));
  for (size_t j = 0; j < n; ++j) {
    if (!(t[j] >= 0) || !std::isfinite(t[j]) || (j && t[j] < t[j - 1]))
      throw std::invalid_argument("invalid timestamps");
    ++counts[id[j]];
  }
  std::partial_sum(counts.begin(), counts.end(), counts.begin());
  for (size_t j = n; j--;)
    by_id[--counts[id[j]]] = j;
  std::fill(counts.begin(), counts.end(), 0u);
  for (size_t j = 0; j < n; ++j)
    ++counts[key[j]];
  std::partial_sum(counts.begin(), counts.end(), counts.begin());
  for (size_t j = n; j--;)
    order[--counts[key[by_id[j]]]] = by_id[j];

  for (size_t begin = 0; begin < n;) {
    size_t left = begin, equal = begin, end = begin;
    int64_t exposed = 0;
    const auto head = order[begin];
    while (end < n) {
      const auto j = order[end];
      if (key[j] != key[head] || id[j] != id[head])
        break;
      while (left < end && t[order[left]] < t[j] - window)
        ++left;
      uint8_t mask = 0;
      if (end > begin) {
        const auto last = t[order[end - 1]];
        if (last < t[j])
          equal = end;
        result.min_gap = std::min(result.min_gap, double(t[j] - last));
        mask = (last >= t[j] - guard ? 1 : 0) |
               (last >= t[j] - target ? 2 : 0) | (last == t[j] ? 4 : 0);
      }
      protection[j] = mask;
      result.simultaneous_pairs += end - equal;
      prior[j] = equal - left;
      exposed += equal > left;
      ++end;
    }
    result.exposed_labels += exposed > 0;
    result.repeated_labels += end > begin + 1;
    result.largest_exposure = std::max(result.largest_exposure, exposed);
    begin = end;
  }
  return result;
}
} // namespace accounting
