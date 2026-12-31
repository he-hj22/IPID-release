#pragma once
#include "allocator.hpp"

// All time is supplied by the caller as coarse integer ticks, never as exact
// arrival times. The log is output-only and does not affect assignment.
namespace distance_clock {
constexpr uint8_t never = UINT8_MAX;
constexpr uint8_t oldest_age = never - 1;

struct alignas(grouped::line) State : grouped::GroupData {
  std::array<uint32_t, 4> counts{};

  // stamp is the last observed coarse tick, age counts completed visits.
  void observe(uint64_t q) {
    if (q == stamp)
      return;
    const auto advance = std::min<uint64_t>(counts.size(), q - stamp);
    for (size_t j = counts.size(); j--;)
      counts[j] = j >= advance ? counts[j - advance] : 0;
    stamp = q;
  }

  void complete(uint32_t groups) {
    for (uint32_t i = 0; i < groups; ++i)
      if (age[i] < oldest_age)
        ++age[i];
    age[group] = 0;
    used = 0;
  }

  uint32_t elapsed_bins(uint64_t packets) const {
    for (uint32_t d = 0; d < counts.size(); ++d) {
      if (packets <= counts[d])
        return d;
      packets -= counts[d];
    }
    return counts.size();
  }

  bool exceeds(uint32_t d, uint64_t packets, uint32_t k) const {
    return (d > k) || (d == k && counts[1] && counts[2] &&
                       packets > uint64_t(k) * counts[1]);
  }

  grouped::Choice select(uint32_t groups, uint32_t width, uint32_t full,
                         uint32_t guard) {
    grouped::Choice recent{groups, never}, oldest{groups, 0};
    for (uint32_t j = 1; j <= groups; ++j) {
      const uint32_t i = (group + j) & (groups - 1);
      const uint32_t g = age[i];
      if (g == never)
        return {i, g};
      const uint64_t lag = uint64_t(g) * width + 1;
      const auto d = elapsed_bins(lag);
      if (exceeds(d, lag, full))
        return {i, g};
      if (exceeds(d, lag, guard) && g < recent.age)
        recent = {i, g};
      if (oldest.group == groups || g > oldest.age)
        oldest = {i, g};
    }
    return recent.group < groups ? recent : oldest;
  }
};
static_assert(sizeof(State) == grouped::line);
static_assert(alignof(State) == grouped::line);

inline std::vector<grouped::Open> assign(size_t n, const int64_t *q,
                                         const uint32_t *key, uint16_t *ids,
                                         uint64_t seed, uint32_t budget,
                                         uint32_t groups, uint32_t block,
                                         uint32_t full, uint32_t guard) {
  const auto buckets = budget / sizeof(State);
  if (!buckets || budget % sizeof(State) || (buckets & (buckets - 1)) ||
      groups < 2 || groups > State{}.age.size() || (groups & (groups - 1)) ||
      full + 1ull != State{}.counts.size() || !guard || guard >= full ||
      block != 8)
    throw std::invalid_argument("invalid distance clock");
  const auto width = grouped::space / groups;
  RNG rng(seed);
  const auto salt = rng();
  std::vector<State> states(buckets);
  for (auto &s : states) {
    s.shift = draw(rng, grouped::space);
    s.age.fill(never);
    s.group = groups - 1;
  }
  std::vector<grouped::Open> tape;
  for (size_t i = 0; i < n; ++i) {
    if (q[i] < 0 || (i && q[i] < q[i - 1]))
      throw std::invalid_argument("expected ordered nonnegative integer clock");
    const uint32_t bucket = grouped::mixed(salt + key[i]) & (buckets - 1);
    auto &s = states[bucket];
    s.observe(q[i]);
    if (!s.used) {
      const auto choice = s.select(groups, width, full, guard);
      s.group = choice.group;
      tape.push_back({i, bucket, s.group, choice.age, s.stamp, s.shift});
    }
    ids[i] = s.take(width, rng);
    if (s.counts[0] < UINT32_MAX)
      ++s.counts[0];
    if (s.used == width)
      s.complete(groups);
  }
  return tape;
}
} // namespace distance_clock
