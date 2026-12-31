// Dense only on the small alphabet of the stored S2 tables. Each new order
// changes the training histogram; no fitted decision is reused across orders.
namespace paired {

struct Transition {
  int start, end, whole;
};
struct Event {
  int older, recent, label;
  int train, test;
};
struct Dataset {
  std::vector<Transition> gaps;
  std::vector<Event> rows;
  int train = 0, test = 0;
  std::vector<int> labels;
  std::vector<int> index;
  Dataset(const Vec<int64_t> &data, int b) : index(K, -1) {
    if (data.ndim() != 2 || data.shape(1) != 6)
      throw std::invalid_argument("expected compressed rows");
    const auto x = data.unchecked<2>();
    std::vector<int> seen(K * b, -1);
    // Use the sorted union of possible labels for storage only. All R3
    // denominators use K, even when the effective alphabet is small.
    auto transition = [&](int d, int &end) {
      if (d < 0)
        return -1;
      int start = (end - d + K) % b;
      int &id = seen[end * K + d];
      if (id < 0) {
        int whole = d + start - end;
        id = int(gaps.size());
        gaps.push_back({start, end, whole});
        int radius = start == end ? 0 : b - 1;
        for (int k = -radius; k <= radius; ++k)
          index[(whole + k + K) % K] = 0;
      }
      end = start;
      return id;
    };
    for (py::ssize_t i = 0; i < data.shape(0); ++i) {
      if (x(i, 0) < 0 || x(i, 0) >= b || x(i, 1) < -1 || x(i, 1) >= K ||
          x(i, 2) < -1 || x(i, 2) >= K || x(i, 3) < 0 || x(i, 3) >= K ||
          (x(i, 1) >= 0 && x(i, 2) < 0) || x(i, 4) < 0 || x(i, 5) < 0 ||
          x(i, 4) > INT32_MAX - train || x(i, 5) > INT32_MAX - test)
        throw std::invalid_argument("invalid history, count or phase");
      int end = x(i, 0);
      int y = transition(x(i, 3), end);
      int a = transition(x(i, 2), end);
      int c = transition(x(i, 1), end);
      rows.push_back({c, a, y, int(x(i, 4)), int(x(i, 5))});
      train += x(i, 4);
      test += x(i, 5);
    }
    if (!train || !test)
      throw std::invalid_argument("empty half");
    for (int i = 0; i < K; ++i)
      if (index[i] >= 0) {
        index[i] = int(labels.size());
        labels.push_back(i);
      }
  }
};

struct Count {
  int fit = 0, held = 0;
};
struct Context {
  int a, c, total = 0;
};
struct Marginal {
  std::vector<int> counts, total;
  std::vector<double> p;
  int m;
  explicit Marginal(int m)
      : counts(size_t(m + 1) * m), total(m + 1), p(counts.size()), m(m) {}
  void clear() {
    std::fill(counts.begin(), counts.end(), 0);
    std::fill(total.begin(), total.end(), 0);
  }
  void add(int lag, int y, int n) {
    if (lag != m) {
      counts[lag * m + y] += n;
      total[lag] += n;
    }
  }
  void fit(const std::vector<double> &base, double beta) {
    for (int i = 0; i <= m; ++i) {
      double *row = p.data() + i * m;
      if (!total[i])
        std::copy(base.begin(), base.end(), row);
      else
        for (int j = 0; j < m; ++j)
          row[j] = (counts[i * m + j] + beta * base[j]) / (total[i] + beta);
    }
  }
};

struct Scorer {
  int m;
  double alpha, beta;
  std::vector<int> symbol;
  std::vector<int> position;
  std::vector<Context> contexts;
  std::vector<Count> cube;
  std::vector<Count> freq;
  std::vector<double> base;
  Marginal first, second;
  explicit Scorer(const Dataset &d, double a, double b)
      : m(int(d.labels.size())), alpha(a), beta(b), symbol(d.gaps.size() + 1),
        position(size_t(m + 1) * (m + 1)), freq(m), base(m), first(m),
        second(m) {
    symbol[0] = m; // sentinel has no training counts
  }
  void compute(const Dataset &d, const int *pi, double *out) {
    size_t next = 1;
    for (auto t : d.gaps)
      symbol[next++] = d.index[(t.whole + pi[t.end] - pi[t.start] + K) % K];
    std::fill(position.begin(), position.end(), -1);
    std::fill(freq.begin(), freq.end(), Count{});
    first.clear();
    second.clear();
    contexts.clear();
    cube.clear();
    for (const auto &e : d.rows) {
      int a = symbol[1 + e.recent], c = symbol[1 + e.older],
          y = symbol[1 + e.label];
      int &idx = position[a * (m + 1) + c];
      if (idx < 0) {
        idx = int(contexts.size());
        contexts.push_back({a, c});
        cube.resize(cube.size() + m);
      }
      Count &v = cube[idx * m + y];
      v.fit += e.train;
      v.held += e.test;
      if (c != m)
        contexts[idx].total += e.train;
      freq[y].fit += e.train;
      freq[y].held += e.test;
      first.add(a, y, e.train);
      second.add(c, y, e.train);
    }
    int mode = 0;
    long double u_loss = 0, loss = 0;
    for (int y = 0; y < m; ++y) {
      if (freq[y].fit > freq[mode].fit)
        mode = y;
      base[y] = (freq[y].fit + alpha / K) / (d.train + alpha);
      if (freq[y].held)
        u_loss -= freq[y].held * std::log2(base[y]);
    }
    first.fit(base, beta);
    second.fit(base, beta);
    int train_hits = 0, hits = 0, seen = 0;
    const Count *row = cube.data();
    for (auto h : contexts) {
      const double *p = first.p.data() + h.a * m,
                   *q = second.p.data() + h.c * m;
      int best = 0;
      double high = -1;
      for (int y = 0; y < m; ++y) {
        double add = (p[y] + q[y]) / 2;
        double prob =
            h.total ? (row[y].fit + beta * add) / (h.total + beta) : add;
        if (prob > high) {
          high = prob;
          best = y;
        }
        if (row[y].held) {
          loss -= row[y].held * std::log2(prob);
          if (h.total)
            seen += row[y].held;
        }
      }
      train_hits += row[best].fit;
      hits += row[best].held;
      row += m;
    }
    out[0] = d.labels[mode];
    out[1] = freq[mode].held;
    out[2] = u_loss / d.test;
    out[3] = train_hits;
    out[4] = hits;
    out[5] = loss / d.test;
    out[6] = seen;
  }
};

inline Vec<double> scores(Vec<int> order, Vec<int64_t> rows, double alpha,
                          double beta) {
  Orders family(order);
  if (!std::isfinite(alpha) || !std::isfinite(beta) || alpha <= 0 || beta <= 0)
    throw std::invalid_argument("invalid smoothing");
  Dataset data(rows, family.b);
  // This dense kernel is for small S2 alphabets. Keep all offsets and
  // products in range and reject incompatible datasets before allocation.
  auto m = data.labels.size();
  if (m * (m + 1) * (m + 1) > INT32_MAX)
    throw std::invalid_argument("too many labels for the dense S2 kernel");
  Scorer score(data, alpha, beta);
  Vec<double> result({family.count, 7});
  for (int j = 0; j < family.count; ++j)
    score.compute(data, family.data + j * family.b,
                  result.mutable_data() + 7 * j);
  return result;
}
} // namespace paired
