# Evaluating and Improving IPv4 ID Allocation under Bursty and Skewed Traffic

[中文](README.md) · [Executive Summary](reports/summary/executive-summary.pdf) · [Research Report](reports/paper/research-report.pdf) · [Slides](reports/presentation/presentation.pdf) · [Supplementary Material](reports/supplementary/supplementary-material.pdf)

IPv4 uses a 16-bit Identification (IPID) field to reassemble packet fragments, limiting the space to 65,536 values. Under high-rate bursts toward skewed destinations, a single `(source, destination, protocol)` key can exhaust the entire space within one observation window. Even when immediate reuse inside the window is unavoidable, the reuse order still determines whether subsequent packets collide.

On 32 held-out synthetic paths (`last` batch) with prolonged bursts and Zipf-distributed destinations, Packet-Distance Reuse Scheduling (PDRS, `Jφ` in figures, `Jphi` in machine-readable records) reduced the mean potential conflict rate from **14.96588% to 12.69960%**. Both the per-bucket baseline `B` and PDRS used a 16 KiB allocation table and identical clock boundaries. The paired reduction was **2.26628 percentage points** (95% t-CI: `[2.11239, 2.42017]`, relative reduction 15.14%), averaging 118,819 fewer conflict packets per path.

A packet counts once as a potential conflict if at least one prior packet with the same source, destination, protocol, and simulated IPID appears in $[t - T, t)$. Potential conflict rate divides this count by total packets.

## Key Findings

| Area | Experiments | Finding |
|---|---|---|
| [Traffic and Capacity](docs/traffic/README.md) | E01–E08 | Under prolonged bursts with skewed destinations, a single hot key exhausts the 16-bit IPID space even with dedicated per-destination counters. |
| [Predictability](docs/predictability/README.md) | E09–E13 | Fixed bijective relabeling preserves all equality relations and conflict indicators, while reducing modal-increment hit rate from 91.95% to 27.17%; two-lag joint prediction reaches 88.98%. |
| [Reuse Scheduling](docs/allocation/README.md) | E14–E21 | PDRS lowers the held-out mean conflict rate; gains concentrate on the second busiest destination, the remaining 1,022 destinations average ~7,500 additional conflict packets per path, median single-thread latency increases from 6.35 ns to 34.85 ns (5.49×), and an earlier batch contains a counterexample. |

## Reproduction

Environment: Linux x86-64, `uv`, CPython 3.13 with development headers, GNU Make, and a C++17 compiler. From the repository root:

```sh
make setup
make plan EXP=all
make reproduce EXP=E20 TRIAL=0
```

Omit `TRIAL=0` to run all 32 held-out paths for E20. Use `make reproduce-core` for all synthetic and analytical experiments, or `make reproduce-all` with [locally prepared MAWI inputs](reproduction/datasets.md).

See [reproduction/README.md](reproduction/README.md) for trial verification and 32-path paired aggregation, [figures/README.md](figures/README.md) for the 22 figures, and [experiments/README.md](experiments/README.md) for per-experiment configs and archives.
