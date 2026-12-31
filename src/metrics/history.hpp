#pragma once
#include <algorithm>
#include <cstdint>
#include <vector>
// Store the latest index per (tuple, ID); an equal-time batch inherits
// the first member's result, keeping the right endpoint open.
template <typename Time>
void history(size_t n, const Time *t, const uint32_t *key, const uint16_t *id,
             Time window, Time dt, uint8_t *hit, int32_t *increment,
             int32_t *pair = nullptr, int32_t *prior = nullptr) {
  if (!n)
    return;
  uint32_t top = *std::max_element(key, key + n);
  std::vector<int32_t> prev(top + 1, -1);
  size_t size = 1;
  while (size < 2 * n)
    size *= 2;
  std::vector<int32_t> slots(top ? size : 65536, -1);
  auto code = [&](size_t i) { return (uint64_t(key[i]) << 16) | id[i]; };
  for (size_t i = 0; i < n; i++) {
    uint64_t k = code(i);
    uint64_t h = k * 11400714819323198485ULL;
    size_t pos = top ? ((h ^ (h >> 32)) & (size - 1)) : id[i];
    while (slots[pos] >= 0 && code(slots[pos]) != k)
      pos = (pos + 1) & (size - 1);
    int32_t j = slots[pos];
    hit[i] = j >= 0 && (t[i] == t[j] ? hit[j] : t[j] >= t[i] - window);
    slots[pos] = i;
    int32_t p = prev[key[i]];
    increment[i] =
        p >= 0 && t[i] - t[p] <= dt && (i < n / 2 || size_t(p) >= n / 2)
            ? uint16_t(id[i] - id[p])
            : -1;
    if (pair)
      pair[i] = increment[i] >= 0 ? p : -1;
    if (prior)
      prior[i] = hit[i] ? j : -1;
    prev[key[i]] = i;
  }
}
