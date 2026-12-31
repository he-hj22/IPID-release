#pragma once
#include "allocate.hpp"
#include <array>
#include <limits>

// All inputs are offline keys and event timestamps. There is no network API.
namespace grouped {
constexpr uint32_t space = UINT16_MAX + 1u;
constexpr uint32_t line = 64;
constexpr uint8_t expired = UINT8_MAX;

// A stateless, seeded mixing function for the simulator's compact tuple codes.
// The finalizer constants are those of SplitMix64. No security property
// assumed.
inline uint64_t mixed(uint64_t x) {
  x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
  x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
  return x ^ (x >> 31);
}

struct Choice {
  uint32_t group, age;
};

// One 8-bit age per group, as of the most recently finished group. Additional
// idle time is evaluated lazily on the next opening. No lookahead to its end.
struct GroupData {
  uint64_t stamp = 0;
  // Storage is fixed by the cache line. The active count is checked at entry.
  std::array<uint8_t, line / 2> age{};
  uint16_t shift = 0, used = 0;
  uint8_t group = 0, mask = 0;

  inline uint32_t elapsed(uint64_t now, uint32_t i) const {
    return std::min<uint64_t>(expired, now - stamp + age[i]);
  }

  Choice open(uint64_t now, uint32_t groups, uint32_t full, uint32_t gap,
              bool sequential) {
    Choice fresh{groups, 0}, recent{groups, expired}, oldest{groups, 0};
    for (uint32_t j = 1; j <= groups; ++j) {
      const uint32_t i = (group + j) & (groups - 1);
      const uint32_t a = elapsed(now, i);
      if (sequential || a > full) {
        fresh = {i, a};
        break;
      }
      if (a > gap && a < recent.age)
        recent = {i, a};
      if (oldest.group == groups || a > oldest.age)
        oldest = {i, a};
    }
    Choice result = fresh.group < groups    ? fresh
                    : recent.group < groups ? recent
                                            : oldest;
    group = result.group;
    return result;
  }

  // This is the same within-octet sampling without replacement as Hot::take.
  uint16_t take(uint32_t width, RNG &rng) {
    if (!mask)
      mask = UINT8_MAX;
    unsigned bits = mask;
    for (unsigned j = draw(rng, __builtin_popcount(bits)); j; --j)
      bits &= bits - 1;
    const uint32_t k = __builtin_ctz(bits);
    mask ^= 1u << k;
    const uint16_t id = shift + group * width + (used & ~7u) + k;
    ++used;
    return id;
  }

  void finish(uint64_t now, uint32_t groups) {
    for (uint32_t j = 0; j < groups; ++j)
      age[j] = elapsed(now, j);
    age[group] = 0;
    stamp = now;
    used = 0;
  }
};
struct alignas(line) State : GroupData {};
static_assert(sizeof(State) == line);
static_assert(alignof(State) == line);

struct Open {
  uint64_t index, bucket, group, age, tick, shift;
};

template <typename Time>
inline uint64_t tick(Time t, uint32_t full, uint64_t window) {
  if constexpr (std::is_integral_v<Time>) {
    if (t < 0 || uint64_t(t) >= (uint64_t(1) << 55))
      throw std::invalid_argument("invalid time");
    return uint64_t(t) * full / window;
  } else {
    // The synthetic window is one. With the wider mantissa the product of
    // a binary64 timestamp and a byte is exact, including near boundaries.
    static_assert(std::numeric_limits<long double>::digits >= 61);
    if (!(t >= 0 && t < (uint64_t(1) << 55)))
      throw std::invalid_argument("invalid time");
    return uint64_t((long double)t * full / window);
  }
}

template <typename Time>
std::vector<Open> assign(size_t n, const Time *time, const uint32_t *key,
                         uint16_t *ids, uint64_t seed, uint32_t budget,
                         uint32_t groups, uint32_t block, uint32_t full,
                         uint32_t gap, uint64_t window, bool sequential) {
  const uint32_t buckets = budget / sizeof(State);
  if (!buckets || budget % sizeof(State) || (buckets & (buckets - 1)) ||
      groups < 2 || groups > State{}.age.size() || (groups & (groups - 1)) ||
      block != 8 || !window || !full || full >= expired || gap > full)
    throw std::invalid_argument("invalid grouped allocator");
  const uint32_t width = space / groups;
  RNG rng(seed);
  const auto salt = rng();
  std::vector<State> state(buckets);
  for (auto &s : state) {
    s.shift = draw(rng, space);
    s.age.fill(expired);
    s.group = groups - 1;
  }
  std::vector<Open>
      tape; // Audit only. No reads from this output in allocation.
  for (size_t i = 0; i < n; ++i) {
    if (!(time[i] >= 0 && std::isfinite(time[i])) ||
        (i && time[i] < time[i - 1]))
      throw std::invalid_argument("need ordered nonnegative event times");
    uint32_t bucket = mixed(salt + key[i]) & (buckets - 1);
    auto &s = state[bucket];
    if (!s.used) {
      auto now = tick(time[i], full, window);
      auto decision = s.open(now, groups, full, gap, sequential);
      tape.push_back({i, bucket, decision.group, decision.age, now, s.shift});
    }
    ids[i] = s.take(width, rng);
    if (s.used == width)
      s.finish(tick(time[i], full, window), groups);
  }
  return tape;
}
} // namespace grouped
