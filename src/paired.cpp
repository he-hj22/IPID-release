// B and Jphi share the same clock boundaries and input order.
#include <pybind11/numpy.h>
#include "distance.hpp"
#include "history.hpp"
#include <numeric>
namespace py = pybind11;

template <typename T>
using Array = py::array_t<T, py::array::c_style | py::array::forcecast>;

uint64_t conflicts(size_t n, const double *t, const uint32_t *keys,
                   const uint16_t *ids) {
  std::vector<uint8_t> flags(n);
  std::vector<int32_t> increments(n);
  history(n, t, keys, ids, 1.0, std::numeric_limits<double>::infinity(),
          flags.data(), increments.data());
  return std::accumulate(flags.begin(), flags.end(), uint64_t(0));
}

py::tuple paired(Array<double> time, Array<uint32_t> keys, uint64_t seed,
                 uint64_t allocator_seed, uint32_t buckets, uint32_t domain,
                 uint32_t groups, uint32_t block, uint32_t full, uint32_t guard,
                 bool ids_only, bool count_only = false) {
  if (!buckets || !domain || !full || time.ndim() != 1 || keys.ndim() != 1 ||
      time.size() != keys.size() || !time.size() || time.size() > INT32_MAX)
    throw std::invalid_argument("invalid path or allocation parameters");
  const size_t n = time.size();
  const auto *t = time.data();
  const auto *k = keys.data();
  RNG rng(seed);
  std::vector<Bucket> table(buckets);
  for (auto &b : table)
    b.counter = draw(rng, grouped::space);
  std::vector<uint32_t> mapping(domain);
  for (auto &idx : mapping)
    idx = draw(rng, buckets);
  const double phase = std::generate_canonical<double, 53>(rng);
  std::vector<int64_t> ticks(n);
  std::vector<uint16_t> ids(n);
  for (size_t i = 0; i < n; ++i) {
    const double tick = t[i] * full + phase;
    if (k[i] >= domain || !(t[i] >= 0 && tick < UINT32_MAX) ||
        (i && t[i] < t[i - 1]))
      throw std::invalid_argument("invalid key or timestamp");
    ticks[i] = static_cast<int64_t>(tick);
    ids[i] = next_bucket(table[mapping[k[i]]], ticks[i], rng);
  }
  if (ids_only)
    return py::make_tuple(py::array_t<uint16_t>(n, ids.data()));
  const auto b = conflicts(n, t, k, ids.data());
  if (count_only)
    return py::make_tuple(b);
  distance_clock::assign(n, ticks.data(), k, ids.data(), allocator_seed,
                         buckets * sizeof(Bucket), groups, block, full, guard);
  return py::make_tuple(b, conflicts(n, t, k, ids.data()));
}

PYBIND11_MODULE(_paired, m) {
  m.def("paired", [](Array<double> time, Array<uint32_t> keys, uint64_t seed,
                     uint64_t allocator_seed, uint32_t buckets, uint32_t domain,
                     uint32_t groups, uint32_t block, uint32_t full, uint32_t guard) {
    return paired(time, keys, seed, allocator_seed, buckets, domain, groups,
                  block, full, guard, false);
  });
  m.def("paired", [](Array<double> time, Array<uint32_t> keys, uint64_t seed,
                     uint32_t buckets, uint32_t domain, uint32_t full) {
    return paired(time, keys, seed, 0, buckets, domain, 0, 0, full, 0, true);
  });
  m.def("paired", [](Array<double> time, Array<uint32_t> keys, uint64_t seed,
                     uint32_t buckets, uint32_t domain, uint32_t full, bool count) {
    return paired(time, keys, seed, 0, buckets, domain, 0, 0, full, 0, !count, count);
  });
}
