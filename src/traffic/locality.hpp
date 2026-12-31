#pragma once
#include <algorithm>
#include <cstdint>
#include <stdexcept>
#include <vector>

// Fenwick tree of last occurrences, one bit per seen key. At j the sum
// after the last occurrence p of this key counts distinct intervening keys.
inline void locality(size_t n, const uint32_t *keys, int32_t *previous,
                     int32_t *other) {
  if (n > INT32_MAX)
    throw std::invalid_argument("too many positions");
  if (!n)
    return;
  auto m = *std::max_element(keys, keys + n);
  if (m > 10000000)
    throw std::invalid_argument("use compact labels");
  std::vector<int32_t> last(m + 1, -1), tree(n + 1);
  auto update = [&](size_t i, int inc) {
    for (++i; i <= n; i += i & -i)
      tree[i] += inc;
  };
  int32_t total = 0;
  for (size_t j = 0; j < n; j++) {
    auto p = last[keys[j]];
    previous[j] = p;
    other[j] = -1;
    if (p >= 0) {
      auto d = total;
      for (size_t i = p + 1; i > 0; i -= i & -i)
        d -= tree[i];
      other[j] = d;
      update(p, -1);
    } else
      ++total;
    update(j, 1);
    last[keys[j]] = j;
  }
}
