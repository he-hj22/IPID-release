#pragma once
#include "allocate.hpp"
struct Hot {
  uint64_t key = 0;
  uint32_t last = 0;
  uint16_t base = 0;
  uint8_t protocol =
      0; // space for full tuple; simulator key already includes it
  uint8_t mask = 0;

  uint16_t take(RNG &g, uint32_t tick) {
    last = tick;
    unsigned bits = mask;
    unsigned index = draw(g, __builtin_popcount(bits));
    while (index) {
      bits &= bits - 1;
      --index;
    }
    unsigned offset = __builtin_ctz(bits);
    uint16_t id = base + offset;
    mask ^= 1u << offset;
    if (!mask) {
      base += 8;
      mask = 255;
    }
    return id;
  }
};
static_assert(sizeof(Hot) == 16);
// Optional observations. They consume no words from the allocator's RNG.
struct HotTape {
  std::vector<Bucket> initial;
  uint32_t *bucket, *group;
  uint8_t
      *events; // 1 hot, 2 admit, 4 occupied victim, 8 admission draw succeeded
  uint16_t *first;
  std::vector<uint32_t> jitter;
  double phase = 0;
};
void hot_blocks(size_t n, const double *time, const uint32_t *keys,
                uint16_t *ids, uint64_t seed, double hz, uint32_t budget_slots,
                uint32_t entries, uint32_t ways, uint32_t denominator,
                double idle, uint32_t block_ids, uint8_t *tier = nullptr,
                HotTape *tape = nullptr) {
  if (!entries || !ways || entries % ways || !denominator || !(idle > 0) ||
      !(hz > 0) || block_ids != 8 ||
      entries * sizeof(Hot) >= budget_slots * sizeof(Bucket))
    throw std::invalid_argument("invalid tier parameters");
  if (!n)
    return;
  const auto r = budget_slots - entries * sizeof(Hot) / sizeof(Bucket);
  std::vector<Hot> table(entries);
  std::vector<Bucket> tail(r);
  RNG g(seed);
  for (auto &b : tail)
    b.counter = draw(g, 65536);
  struct Route {
    uint32_t group, bucket;
  };
  std::vector<Route> mapping(size_t(*std::max_element(keys, keys + n)) + 1);
  for (auto &m : mapping)
    m = {draw(g, entries / ways) * ways, draw(g, r)};
  double phase = std::generate_canonical<double, 53>(g);
  if (tape) {
    tape->initial = tail;
    tape->phase = phase;
    tape->jitter.resize(n);
    for (size_t i = 0; i < mapping.size(); i++) {
      tape->bucket[i] = mapping[i].bucket;
      tape->group[i] = mapping[i].group / ways;
    }
    std::fill_n(tape->events, n, 0);
    std::fill_n(tape->first, n, 0);
  }
  const auto age = uint32_t(std::ceil(idle * hz));
  for (size_t i = 0; i < n; i++) {
    const auto key = keys[i];
    auto now = uint32_t(static_cast<uint64_t>(time[i] * hz + phase));
    auto route = mapping[key];
    if (tier)
      tier[i] = 0;
    auto *set = &table[route.group];
    Hot *match = nullptr;
    for (uint32_t j = 0; j < ways; j++) {
      if (set[j].mask && set[j].key == key) {
        match = &set[j];
        break;
      }
    }
    if (match) {
      if (tape)
        tape->events[i] = 1;
      if (tier)
        tier[i] = 1;
      ids[i] = match->take(g, now);
      continue;
    }
    const auto old = tail[route.bucket].counter;
    ids[i] = next_bucket(tail[route.bucket], now, g);
    if (tape)
      tape->jitter[i] = tail[route.bucket].counter - old - 1;
    if (draw(g, denominator))
      continue;
    if (tape)
      tape->events[i] = 8;
    Hot *victim = nullptr;
    uint32_t oldest = age;
    for (uint32_t j = 0; j < ways; j++) {
      if (!set[j].mask) {
        victim = &set[j];
        break;
      }
      uint32_t elapsed = now - set[j].last;
      if (elapsed > oldest) {
        oldest = elapsed;
        victim = &set[j];
      }
    }
    if (victim) {
      if (tape)
        tape->events[i] |= victim->mask ? 6 : 2;
      *victim = Hot{key, now, uint16_t(draw(g, 65536)), 0, 255};
      if (tape)
        tape->first[i] = victim->base;
    }
  }
}
