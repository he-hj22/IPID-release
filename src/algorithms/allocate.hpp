#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

// Inputs are dense, anonymized equivalence classes. No live packet interface.
using RNG = std::mt19937_64;
struct Bucket {
  uint32_t counter = 0, stamp = 0;
};
static_assert(sizeof(Bucket) == 8);
inline uint32_t draw(RNG &g, uint32_t size) {
  return std::uniform_int_distribution<uint32_t>(0, size - 1)(g);
}
inline uint16_t next_bucket(Bucket &b, uint32_t tick, RNG &g) {
  uint32_t gap = tick - b.stamp;
  b.stamp = tick;
  b.counter += 1 + (gap > 1 ? draw(g, gap) : 0);
  return b.counter;
}
void generate(const std::string &name, size_t n, const double *time,
              const uint32_t *keys, uint16_t *ids, uint64_t seed, double hz,
              uint32_t r, uint32_t k) {
  if (!r || k >= 65536 || !(hz > 0))
    throw std::invalid_argument("invalid allocator configuration");
  RNG g(seed);
  if (name == "global_inc") {
    uint16_t id = draw(g, 65536);
    for (size_t i = 0; i < n; i++)
      ids[i] = id++;
  } else if (name == "prng_queue") {
    // Uniform rejection on the complement of the last k grants.
    std::vector<uint16_t> queue(k);
    std::vector<bool> reserved(65536);
    for (size_t i = 0; i < n; i++) {
      uint16_t v;
      do {
        v = draw(g, 65536);
      } while (reserved[v]);
      ids[i] = v;
      if (k) {
        if (i >= k)
          reserved[queue[i % k]] = false;
        reserved[v] = true;
        queue[i % k] = v;
      }
    }
  } else if (name == "linux_per_bucket") {
    if (!n)
      return;
    std::vector<Bucket> buckets(r);
    for (auto &b : buckets)
      b.counter = draw(g, 65536);
    std::vector<uint32_t> mapping(size_t(*std::max_element(keys, keys + n)) +
                                  1);
    for (auto &idx : mapping)
      idx = draw(g, r);
    double phase = std::generate_canonical<double, 53>(g);
    for (size_t i = 0; i < n; i++) {
      auto &b = buckets[mapping[keys[i]]];
      uint32_t tick = static_cast<uint64_t>(time[i] * hz + phase);
      ids[i] = next_bucket(b, tick, g);
    }
  } else
    throw std::invalid_argument("unknown method");
}
