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
