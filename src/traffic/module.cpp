#include <pybind11/numpy.h>
#include "locality.hpp"
#include "../algorithms/allocate.hpp"
#include "../metrics/history.hpp"
#include "../metrics/spacing.hpp"
#include "coupled.hpp"
#include "capacity.hpp"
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
template <class Time>
py::tuple measure(Vec<Time> t, Vec<uint32_t> keys, Vec<uint16_t> ids,
                  Time window, Time dt) {
  validate(t, keys);
  if (t.size() > INT32_MAX || ids.ndim() != 1 || ids.size() != t.size() ||
      !(window > 0) || !(dt > 0))
    throw std::invalid_argument("invalid history input");
  Vec<uint8_t> flags(t.size());
  Vec<int32_t> increments(t.size());
  history(t.size(), t.data(), keys.data(), ids.data(), window, dt,
          flags.mutable_data(), increments.mutable_data());
  return py::make_tuple(flags, increments);
}
PYBIND11_MODULE(_traffic, m) {
  m.def("allocate", [](std::string name, Vec<double> time, Vec<uint32_t> keys,
                       uint64_t seed, double hz, uint32_t r, uint32_t k) {
    validate(time, keys);
    Vec<uint16_t> ids(time.size());
    generate(name, time.size(), time.data(), keys.data(), ids.mutable_data(),
             seed, hz, r, k);
    return ids;
  });
  m.def("history", &measure<double>);
  m.def("history_us", &measure<int64_t>, py::arg("time_us").noconvert(),
        py::arg("keys"), py::arg("ids"), py::arg("window_us"),
        py::arg("dt_us"));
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
  m.def("capacity", [](Vec<double> time, Vec<uint32_t> keys, double window,
                       int64_t space, double fraction) {
    validate(time, keys);
    Vec<uint8_t> rr(time.size());
    auto rows = capacity::evaluate(time.size(), time.data(), keys.data(),
                                   window, space, fraction, rr.mutable_data());
    py::dict result;
    auto column = [&](std::string name, auto getter) {
      Vec<int64_t> x(rows.size());
      for (size_t i = 0; i < rows.size(); ++i)
        x.mutable_data()[i] = getter(rows[i]);
      result[py::str(name)] = x;
    };
    column("n", [](auto &r) { return r.n; });
    column("peak", [](auto &r) { return r.peak; });
    column("floor", [](auto &r) { return r.floor; });
    column("grid", [](auto &r) { return r.grid; });
    column("grid_pairs", [](auto &r) { return r.grid_pairs; });
    column("dual", [](auto &r) { return r.dual; });
    column("witnesses", [](auto &r) { return r.witnesses; });
    auto scores = [&](std::string prefix,
                      capacity::Score capacity::Row::*field) {
      column(prefix, [&](auto &r) { return (r.*field).hits; });
      column(prefix + "_pairs", [&](auto &r) { return (r.*field).pairs; });
      column(prefix + "_short", [&](auto &r) { return (r.*field).shorter; });
      column(prefix + "_max_prior",
             [&](auto &r) { return (r.*field).max_prior; });
    };
    scores("rr", &capacity::Row::rr);
    scores("greedy", &capacity::Row::greedy);
    scores("balanced", &capacity::Row::balanced);
    return py::make_tuple(result, rr);
  });
  m.def("coupled", [](Vec<double> time, Vec<uint32_t> keys, uint64_t seed,
                      double hz, uint32_t r) {
    validate(time, keys);
    auto n = time.size();
    if (!n)
      throw std::invalid_argument("empty trace");
    Vec<uint16_t> reference(n), unit(n), dedicated(n);
    Vec<uint32_t> mapping(*std::max_element(keys.data(), keys.data() + n) + 1);
    double phase = coupled(n, time.data(), keys.data(), seed, hz, r,
                           reference.mutable_data(), unit.mutable_data(),
                           dedicated.mutable_data(), mapping.mutable_data());
    return py::make_tuple(reference, unit, dedicated, mapping, phase);
  });
  m.def("locality", [](Vec<uint32_t> keys) {
    if (keys.ndim() != 1)
      throw std::invalid_argument("need one-dimensional keys");
    Vec<int32_t> previous(keys.size()), other(keys.size());
    locality(keys.size(), keys.data(), previous.mutable_data(),
             other.mutable_data());
    return py::make_tuple(previous, other);
  });
}
