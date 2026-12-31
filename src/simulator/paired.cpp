#include <pybind11/numpy.h>
#include "../algorithms/ablation.hpp"
#include "../algorithms/counted.hpp"
#include "../algorithms/distance.hpp"
#include "../metrics/account.hpp"
#include "../metrics/history.hpp"
#include "../metrics/spacing.hpp"
namespace py = pybind11;
template <class T>
using Vec = py::array_t<T, py::array::c_style | py::array::forcecast>;
template <class Time>
void validate(const Vec<Time> &time, const Vec<uint32_t> &keys) {
  if (time.ndim() != 1 || keys.ndim() != 1 || time.size() != keys.size())
    throw std::invalid_argument("invalid shape");
  Time last = 0;
  for (int64_t i = 0; i < time.size(); i++) {
    Time t = time.data()[i];
    if (!(t >= last) || !std::isfinite(t) || keys.data()[i] > 10000000)
      throw std::invalid_argument("use sorted times and compact key codes");
    last = t;
  }
}
template <class Time, bool audit = false>
py::tuple measure(Vec<Time> t, Vec<uint32_t> keys, Vec<uint16_t> ids,
                  Time window, Time dt) {
  validate(t, keys);
  if (t.size() > INT32_MAX || ids.ndim() != 1 || ids.size() != t.size() ||
      !(window > 0) || !(dt > 0))
    throw std::invalid_argument("invalid history input");
  Vec<uint8_t> flags(t.size());
  Vec<int32_t> increments(t.size());
  if constexpr (audit) {
    // The hit flag handles ties. Choosing a unique predecessor for an
    // attribution, however, requires an unambiguous event ordering.
    for (int64_t i = 1; i < t.size(); ++i)
      if (t.data()[i - 1] == t.data()[i])
        throw std::invalid_argument(
            "attribution requires strictly ordered times");
    Vec<int32_t> pair(t.size()), prior(t.size());
    history(t.size(), t.data(), keys.data(), ids.data(), window, dt,
            flags.mutable_data(), increments.mutable_data(),
            pair.mutable_data(), prior.mutable_data());
    return py::make_tuple(flags, increments, pair, prior);
  }
  history(t.size(), t.data(), keys.data(), ids.data(), window, dt,
          flags.mutable_data(), increments.mutable_data());
  return py::make_tuple(flags, increments);
}
py::tuple output(Vec<uint16_t> ids, const std::vector<grouped::Open> &tape) {
  Vec<uint64_t> opened({py::ssize_t(tape.size()), py::ssize_t(6)});
  auto p = opened.mutable_data();
  for (const auto &o : tape) {
    *p++ = o.index;
    *p++ = o.bucket;
    *p++ = o.group;
    *p++ = o.age;
    *p++ = o.tick;
    *p++ = o.shift;
  }
  return py::make_tuple(ids, opened);
}

template <class Time>
py::tuple allocate(Vec<Time> t, Vec<uint32_t> keys, uint64_t seed,
                   uint32_t budget, uint32_t groups, uint32_t block,
                   uint32_t full, uint32_t gap, uint64_t window,
                   bool sequential) {
  if (t.ndim() != 1 || keys.ndim() != 1 || keys.size() != t.size())
    throw std::invalid_argument("mismatched times and keys");
  Vec<uint16_t> ids(t.size());
  const auto tape =
      grouped::assign(t.size(), t.data(), keys.data(), ids.mutable_data(), seed,
                      budget, groups, block, full, gap, window, sequential);
  return output(ids, tape);
}

py::tuple with_counts(Vec<int64_t> ticks, Vec<uint32_t> keys, uint64_t seed,
                      uint32_t budget, uint32_t groups, uint32_t block,
                      uint32_t full, uint32_t gap, uint32_t coarse) {
  if (ticks.ndim() != 1 || keys.ndim() != 1 || ticks.size() != keys.size())
    throw std::invalid_argument("mismatched ticks and keys");
  Vec<uint16_t> ids(ticks.size());
  const auto tape = counted::assign(ticks.size(), ticks.data(), keys.data(),
                                    ids.mutable_data(), seed, budget, groups,
                                    block, full, gap, coarse);
  return output(ids, tape);
}

py::tuple with_distance(Vec<int64_t> ticks, Vec<uint32_t> keys, uint64_t seed,
                        uint32_t budget, uint32_t groups, uint32_t block,
                        uint32_t full, uint32_t guard) {
  if (ticks.ndim() != 1 || keys.ndim() != 1 || ticks.size() != keys.size())
    throw std::invalid_argument("mismatched ticks and keys");
  Vec<uint16_t> ids(ticks.size());
  const auto tape = distance_clock::assign(
      ticks.size(), ticks.data(), keys.data(), ids.mutable_data(), seed, budget,
      groups, block, full, guard);
  return output(ids, tape);
}

Vec<uint16_t> bucket_at_ticks(Vec<int64_t> q, Vec<uint32_t> keys, uint64_t seed,
                              uint32_t buckets, uint32_t domain) {
  if (!buckets || !domain || q.ndim() != 1 || keys.ndim() != 1 ||
      q.size() != keys.size())
    throw std::invalid_argument("bad dimensions");
  RNG rng(seed);
  std::vector<Bucket> state(buckets);
  for (auto &s : state)
    s.counter = draw(rng, grouped::space);
  std::vector<uint32_t> mapping(domain);
  for (auto &b : mapping)
    b = draw(rng, buckets);
  std::generate_canonical<double, 53>(rng);
  Vec<uint16_t> ids(q.size());
  for (py::ssize_t i = 0; i < q.size(); ++i) {
    auto k = keys.data()[i];
    auto t = q.data()[i];
    if (k >= domain || t < 0 || t > UINT32_MAX || (i && t < q.data()[i - 1]))
      throw std::invalid_argument("invalid domain or tick");
    ids.mutable_data()[i] = next_bucket(state[mapping[k]], t, rng);
  }
  return ids;
}

Vec<uint32_t> routes(Vec<uint32_t> keys, uint64_t seed, uint32_t count) {
  if (keys.ndim() != 1 || !count || (count & (count - 1)))
    throw std::invalid_argument("bad route arguments");
  Vec<uint32_t> values(keys.size());
  auto salt = RNG(seed)();
  for (py::ssize_t i = 0; i < keys.size(); ++i)
    values.mutable_data()[i] =
        grouped::mixed(salt + keys.data()[i]) & (count - 1);
  return values;
}

template <class Time>
py::tuple account(Vec<Time> time, Vec<uint32_t> keys, Vec<uint16_t> ids,
                  Time window, Time guard, Time target) {
  if (time.ndim() != 1 || keys.ndim() != 1 || ids.ndim() != 1 ||
      keys.size() != time.size() || ids.size() != time.size())
    throw std::invalid_argument("bad input lengths");
  Vec<uint32_t> prior(time.size());
  Vec<uint8_t> masks(time.size());
  const auto s = accounting::scan(time.size(), time.data(), keys.data(),
                                  ids.data(), window, guard, target,
                                  prior.mutable_data(), masks.mutable_data());
  py::dict d;
  d["simultaneous_pairs"] = s.simultaneous_pairs;
  d["exposed_labels"] = s.exposed_labels;
  d["repeated_labels"] = s.repeated_labels;
  d["largest_exposure"] = s.largest_exposure;
  if (std::isfinite(s.min_gap))
    d["min_gap_T"] = s.min_gap / window;
  else
    d["min_gap_T"] = py::none();
  return py::make_tuple(prior, masks, d);
}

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
  m.def("baseline", [](std::string name, Vec<double> time, Vec<uint32_t> keys,
                       uint64_t seed, double hz, uint32_t r, uint32_t k) {
    validate(time, keys);
    Vec<uint16_t> ids(time.size());
    generate(name, time.size(), time.data(), keys.data(), ids.mutable_data(),
             seed, hz, r, k);
    return ids;
  });
  m.def("history", &measure<double>);
  m.def("audit_history", &measure<double, true>);
  m.def("audit_history_us", &measure<int64_t, true>,
        py::arg("time_us").noconvert(), py::arg("keys"), py::arg("ids"),
        py::arg("window_us"), py::arg("dt_us"));
  m.def("history_us", &measure<int64_t>, py::arg("time_us").noconvert(),
        py::arg("keys"), py::arg("ids"), py::arg("window_us"),
        py::arg("dt_us"));
  m.def("hot", [](Vec<double> time, Vec<uint32_t> keys, uint64_t seed,
                  double hz, uint32_t r, uint32_t entries, uint32_t ways,
                  uint32_t denom, double idle, uint32_t block_ids) {
    validate(time, keys);
    Vec<uint16_t> ids(time.size());
    hot_blocks(time.size(), time.data(), keys.data(), ids.mutable_data(), seed,
               hz, r, entries, ways, denom, idle, block_ids);
    return ids;
  });
  m.def("audit_hot", [](Vec<double> time, Vec<uint32_t> keys, uint64_t seed,
                        double hz, uint32_t r, uint32_t entries, uint32_t ways,
                        uint32_t denom, double idle, uint32_t block_ids) {
    validate(time, keys);
    Vec<uint16_t> ids(time.size());
    Vec<uint8_t> tier(time.size());
    hot_blocks(time.size(), time.data(), keys.data(), ids.mutable_data(), seed,
               hz, r, entries, ways, denom, idle, block_ids,
               tier.mutable_data());
    return py::make_tuple(ids, tier);
  });
  m.def("hot_controls", [](Vec<double> time, Vec<uint32_t> keys, uint64_t seed,
                           double hz, uint32_t r, uint32_t entries,
                           uint32_t ways, uint32_t denom, double idle,
                           uint32_t block_ids, uint64_t auxiliary) {
    validate(time, keys);
    const auto n = time.size();
    if (!n || !std::isfinite(hz) || !std::isfinite(idle) || !(hz > 0) ||
        time.data()[n - 1] * hz >= UINT32_MAX || idle * hz >= UINT32_MAX)
      throw std::invalid_argument(
          "require a nonempty trace within the tick horizon");
    const auto count = *std::max_element(keys.data(), keys.data() + n) + 1;
    Vec<uint16_t> original(n), base(n), matched(n), tail(n), tick(n), serial(n),
        restart(n), carry(n);
    Vec<uint8_t> events(n);
    Vec<uint32_t> bucket(count), groups(count), expanded(count);
    HotTape tape{{},
                 bucket.mutable_data(),
                 groups.mutable_data(),
                 events.mutable_data(),
                 base.mutable_data(),
                 {}};
    hot_blocks(n, time.data(), keys.data(), original.mutable_data(), seed, hz,
               r, entries, ways, denom, idle, block_ids, nullptr, &tape);
    ablation::replay(
        n, time.data(), keys.data(), original.data(), hz, r, auxiliary, tape,
        {matched.mutable_data(), tail.mutable_data(), tick.mutable_data(),
         serial.mutable_data(), restart.mutable_data(), carry.mutable_data(),
         expanded.mutable_data()});
    py::dict result;
    result["P"] = original;
    result["M"] = matched;
    result["T"] = tail;
    result["I"] = tick;
    result["S"] = serial;
    result["R"] = restart;
    result["C"] = carry;
    result["phase"] = tape.phase;
    result["base"] = base;
    result["events"] = events;
    result["map"] = bucket;
    result["groups"] = groups;
    result["expanded_map"] = expanded;
    return result;
  });
  m.def("spacing", [](Vec<double> time, int64_t space, double window,
                      double gap, double audit) {
    if (time.ndim() != 1 || time.size() > INT32_MAX)
      throw std::invalid_argument("expected a one-dimensional trace");
    Vec<uint16_t> labels(time.size());
    auto score = spacing::minimum(time.size(), time.data(), space, window, gap,
                                  audit, labels.mutable_data());
    py::dict result;
    result["blocked_at"] = score.blocked_at;
    if (score.blocked_at < 0) {
      result["labels"] = labels;
      result["hits"] = score.hits;
      result["pairs"] = score.pairs;
      result["max_prior"] = score.max_prior;
      result["shorter"] = score.protected_hits;
    }
    return result;
  });
  m.attr("state_bytes") = sizeof(grouped::State);
  m.attr("bucket_bytes") = sizeof(Bucket);
  m.attr("rng_bytes") = sizeof(RNG);
  m.attr("counted_bytes") = sizeof(counted::State);
  m.attr("distance_bytes") = sizeof(distance_clock::State);
  m.def("with_distance", &with_distance, py::arg("ticks").noconvert(),
        py::arg("keys").noconvert(), py::arg("seed"), py::arg("budget"),
        py::arg("groups"), py::arg("block"), py::arg("full"), py::arg("guard"));
  m.def("phase", &counted::phase);
  m.def("bucket_at_ticks", &bucket_at_ticks);
  m.def("with_counts", &with_counts, py::arg("ticks").noconvert(),
        py::arg("keys").noconvert(), py::arg("seed"), py::arg("budget"),
        py::arg("groups"), py::arg("block"), py::arg("full"), py::arg("gap"),
        py::arg("coarse"));
  m.def("account", &account<double>);
  m.def("account_us", &account<int64_t>);
  m.def("routes", &routes);
  m.def("allocate", &allocate<double>);
  m.def("allocate_us", &allocate<int64_t>);
}
