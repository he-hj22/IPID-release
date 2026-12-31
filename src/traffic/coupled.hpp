#pragma once
#include "../algorithms/allocate.hpp"

// Counterfactuals on one fixed random bucket map. The reference branch
// consumes exactly the same words as generate(). A separate copy of the
// post-map state drives the dedicated clock, with its own tick gaps.
inline double coupled(size_t n, const double *t, const uint32_t *key,
                      uint64_t seed, double hz, uint32_t r, uint16_t *reference,
                      uint16_t *unit, uint16_t *dedicated, uint32_t *mapping) {
  if (!n || !r || !(hz > 0) || !std::isfinite(hz))
    throw std::invalid_argument("invalid coupling parameters");
  const auto m = *std::max_element(key, key + n) + 1;
  RNG g(seed);
  std::vector<Bucket> shared(r), isolated(m);
  std::vector<uint16_t> plain(r);
  for (size_t j = 0; j < r; j++)
    plain[j] = shared[j].counter = draw(g, 65536);
  for (uint32_t j = 0; j < m; j++) {
    mapping[j] = draw(g, r);
    isolated[j].counter = shared[mapping[j]].counter;
  }
  auto phase = std::generate_canonical<double, 53>(g);
  RNG private_clock = g;
  for (size_t j = 0; j < n; ++j) {
    auto k = key[j], b = mapping[k];
    auto tick = static_cast<uint32_t>(static_cast<uint64_t>(t[j] * hz + phase));
    reference[j] = next_bucket(shared[b], tick, g);
    dedicated[j] = next_bucket(isolated[k], tick, private_clock);
    unit[j] = ++plain[b];
  }
  return phase;
}
