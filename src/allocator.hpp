#pragma once
#include "allocate.hpp"
#include <array>
#include <limits>

// All inputs are offline keys and event timestamps. There is no network API.
namespace grouped {
constexpr uint32_t space = UINT16_MAX + 1u;
constexpr uint32_t line = 64;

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

};

struct Open {
  uint64_t index, bucket, group, age, tick, shift;
};

} // namespace grouped
