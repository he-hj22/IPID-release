#pragma once
#include "allocator.hpp"

// The adapter deliberately has no access to real timestamps or to a suffix.
namespace counted {
struct alignas(grouped::line) State : grouped::GroupData {
  uint64_t source = 0;
  uint32_t current = 0, previous = 0;

  void observe(uint64_t q) {
    if (q != source) {
      previous = q == source + 1 ? current : 0;
      source = q;
      current = 0;
    }
  }

  uint64_t estimate(uint64_t ratio) const {
    const auto offset =
        previous ? std::min(ratio - 1, ratio * current / previous) : 0;
    return source * ratio + offset;
  }
};
static_assert(sizeof(State) == sizeof(grouped::State));
static_assert(alignof(State) == grouped::line);

inline std::vector<grouped::Open>
assign(size_t n, const int64_t *q, const uint32_t *key, uint16_t *ids,
       uint64_t seed, uint32_t budget, uint32_t groups, uint32_t block,
       uint32_t full, uint32_t gap, uint32_t coarse) {
  const auto count = budget / sizeof(State);
  if (!count || budget % sizeof(State) || (count & (count - 1)) || groups < 2 ||
      groups > State{}.age.size() || (groups & (groups - 1)) || block != 8 ||
      !coarse || !full || full >= grouped::expired || full % coarse ||
      gap > full)
    throw std::invalid_argument("invalid count and clock settings");
  const auto width = grouped::space / groups;
  const uint64_t ratio = full / coarse;
  RNG rng(seed);
  const auto salt = rng();
  std::vector<State> states(count);
  for (auto &s : states) {
    s.shift = draw(rng, grouped::space);
    s.age.fill(grouped::expired);
    s.group = groups - 1;
  }
  std::vector<grouped::Open> log;
  for (size_t i = 0; i < n; ++i) {
    if (q[i] < 0 || q[i] >= (int64_t(1) << 55) || (i && q[i] < q[i - 1]))
      throw std::invalid_argument("invalid source tick");
    const uint32_t b = grouped::mixed(salt + key[i]) & (count - 1);
    auto &s = states[b];
    s.observe(q[i]);
    if (!s.used) {
      const auto now = s.estimate(ratio);
      auto decision = s.open(now, groups, full, gap, false);
      log.push_back({i, b, decision.group, decision.age, now, s.shift});
    }
    ids[i] = s.take(width, rng);
    if (s.used == width)
      s.finish(s.estimate(ratio), groups);
    if (s.current != UINT32_MAX)
      ++s.current;
  }
  return log;
}

// Recreate the external B clock phase from the declared full key domain.
// No clock phase or B-specific state is passed to the counted allocator.
inline double phase(uint64_t seed, uint32_t buckets, uint32_t domain) {
  if (!buckets || !domain)
    throw std::invalid_argument("empty domain");
  RNG rng(seed);
  for (uint32_t i = 0; i < buckets; ++i)
    draw(rng, grouped::space);
  for (uint32_t i = 0; i < domain; ++i)
    draw(rng, buckets);
  return std::generate_canonical<double, 53>(rng);
}
} // namespace counted
