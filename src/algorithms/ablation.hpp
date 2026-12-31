#pragma once
#include "hot.hpp"

namespace ablation {
struct Output {
  uint16_t *matched, *tail, *tick, *serial, *restart, *carry;
  uint32_t *expanded;
};

// Conditional on the recorded gap width w and sampled jitter v, the
// underlying uniform lies in [v/w,(v+1)/w). Project this conditional
// distribution onto a new gap. When widths agree, replay v exactly.
// A fresh common 64-bit word per position couples the alternative paths.
inline uint32_t project(uint32_t w, uint32_t v, uint32_t target, uint64_t word,
                        RNG &fallback) {
  if (target <= 1)
    return 0;
  if (target == w)
    return v;
  const auto product = __uint128_t(word) * target;
  uint32_t z = product >> 64;
  // Rejection removes the bias when target is not a power of two.
  if (uint64_t(product) < target &&
      uint64_t(product) < -uint64_t(target) % target)
    z = draw(fallback, target);
  return (uint64_t(v) * target + z) / w;
}

struct Episode {
  Bucket private_tick{};
  uint16_t serial = 0, restart = 0, shift = 0;
};

inline void replay(size_t n, const double *t, const uint32_t *keys,
                   const uint16_t *original, double hz, uint32_t budget,
                   uint64_t seed, const HotTape &tape, Output out) {
  RNG extra(seed);
  const auto small = tape.initial.size();
  const auto m = *std::max_element(keys, keys + n) + 1;
  auto tail = tape.initial, full = tape.initial;
  full.resize(budget);
  for (size_t j = small; j < budget; j++)
    full[j].counter = draw(extra, 65536);
  for (size_t j = 0; j < m; j++) {
    auto other = draw(extra, budget);
    out.expanded[j] = other < small ? tape.bucket[j] : other;
  }
  std::vector<uint32_t> stamp(small);
  std::vector<Episode> state(m);
  for (size_t i = 0; i < n; i++) {
    auto key = keys[i], b = tape.bucket[key];
    auto tick = uint32_t(static_cast<uint64_t>(t[i] * hz + tape.phase));
    auto event = tape.events[i];
    auto w = event == 1 ? 1u : std::max(1u, tick - stamp[b]);
    auto v = tape.jitter[i];
    if (v >= w)
      throw std::logic_error("inconsistent tail draw");
    auto word = extra();
    auto advance = [&](Bucket &a) -> uint16_t {
      auto gap = tick - a.stamp;
      a.stamp = tick;
      a.counter += 1 + project(w, v, gap, word, extra);
      return a.counter;
    };
    out.matched[i] = advance(full[out.expanded[key]]);
    out.tail[i] = advance(tail[b]);
    auto &st = state[key];
    if (event == 1) {
      out.tick[i] = advance(st.private_tick);
      out.serial[i] = ++st.serial;
      out.restart[i] = st.restart++;
      out.carry[i] = original[i] + st.shift;
    } else {
      stamp[b] = tick;
      out.tick[i] = out.serial[i] = out.restart[i] = out.carry[i] = original[i];
      if (event & 2) {
        st.private_tick = Bucket{original[i], tick};
        st.serial = original[i];
        st.restart = tape.first[i];
        st.shift = original[i] + 1 - tape.first[i];
      }
    }
  }
}
} // namespace ablation
