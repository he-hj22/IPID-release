# Evaluating and Improving IPv4 ID Allocation under Bursty and Skewed Traffic

[中文](README.md) · [Summary](reports/executive-summary.pdf) · [Study](reports/research-report.pdf) · [Slides](reports/presentation.pdf) · [Evidence](results/README.md)

IPv4 has 65,536 identifiers. When a popular destination exhausts this space within a reassembly window, which group should the allocator reuse first?

On 32 held-out synthetic paths with prolonged bursts and Zipf-distributed destinations, packet-distance scheduling (Jφ) reduced the mean potential conflict rate from **14.96588% to 12.69960%**. The baseline and candidate shared the same 16 KiB table budget and clock boundaries. The paired reduction was 2.26628 percentage points (95% t interval 2.11239–2.42017). The second busiest destination accounted for most of the gain. Outside the two busiest destinations, the mean number of conflict packets rose by about 7,500 per path. Median single-thread simulation time per packet increased from 6.35 to 34.85 ns.

A packet counts once if an earlier packet with the same source, destination, protocol and simulated ID exists in [t−T, t). Actual reassembly failures and deployment benefits remain unmeasured. MAWI provided traffic timing and anonymized communication classes for offline replay.

## Three questions

1. [Traffic](figures/traffic.pdf) — Concentration and bursts together can exhaust a single key’s ID space even with dedicated counters.
2. [Prediction](figures/predictability.pdf) — A fixed bijection preserved every conflict flag. On the relabeled sequence, two-lag prediction reached 88.98% compared with 27.17% for the modal increment.
3. [Scheduling](figures/allocation.pdf) — Changing the reuse order reduced conflicts on all 32 final paths. An earlier counterexample and [per-destination costs](figures/destinations.pdf) limit generalization.

## Run locally

Use Linux x86-64, uv, CPython 3.13, GNU Make and a C++17 compiler. Run `make setup` then `make summarize` to aggregate published counts. Run `make traffic` and `make predictability` for one original path each. Use `make sample` for one final paired path or `make allocation` for all 32. Generated results go to fresh directories under `runs/`. The [source map](reproduction/provenance.csv) identifies the original tables. The report and interactive exhibits are in Chinese. Authorship and redistribution terms await confirmation.
