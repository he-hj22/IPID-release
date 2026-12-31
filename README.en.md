# Evaluating and Improving IPv4 ID Allocation under Bursty and Skewed Traffic

[中文](README.md) · [Summary](reports/summary/executive-summary.pdf) · [Report](reports/paper/research-report.pdf) · [Slides](reports/presentation/presentation.pdf) · [Supplement](reports/supplementary/supplementary-material.pdf)

A burst to one destination can exhaust all 65,536 IPv4 identifiers within a single observation window. Even when the current packet must reuse an ID, the choice can leave another ID free for the next packet. We test this idea by changing the order in which a sender reuses groups of IDs.

On 32 held-out synthetic paths with prolonged bursts and Zipf-distributed destinations, packet-distance reuse scheduling (PDRS, Jφ) reduced the mean potential conflict rate from **14.96588% to 12.69960%**. Both methods used a 16 KiB allocation table and identical clock boundaries. The paired reduction was 2.26628 percentage points (95% t interval 2.11239–2.42017). Most of the gain came from the second busiest destination. Outside the two busiest destinations, the mean number of conflict packets rose by about 7,500 per path. Median single-thread simulation time per packet increased from 6.35 to 34.85 ns.

A packet counts once if a previous packet with the same source, destination, protocol and simulated ID exists in [t−T, t). These simulations do not measure actual reassembly failures. MAWI supplies communication classes and timing only.

|Question|Experiments|Finding|
|---|---|---|
|[Traffic and capacity](docs/traffic/README.md)|E01–E08|A single key can exhaust its ID space even with dedicated counters.|
|[Prediction](docs/predictability/README.md)|E09–E13|Fixed relabeling preserves all equality relationships. On the relabeled sequence, two-lag prediction reached 88.98% compared with 27.17% for the modal increment.|
|[Reuse scheduling](docs/allocation/README.md)|E14–E21|The held-out mean improved, with costs for less frequent destinations and an earlier counterexample.|

## Reproduce the comparison on this page

Use Linux x86-64, uv, CPython 3.13 with headers, Make and GNU C++17. Run `make setup`, then `make plan EXP=all`. Use `make reproduce EXP=E20 TRIAL=0` for one final paired input or omit TRIAL for all 32. `make reproduce-core` runs the synthetic and theoretical experiments. `make reproduce-all` also requires [locally prepared MAWI inputs](reproduction/datasets.md). Runs save raw measurements to new directories without rendering plots, tables or reports.

The [walkthrough](reproduction/README.md) compares trial 0 with the historical records and computes the paired mean for all 32 trials. In the raw output, B denotes the baseline and Jphi denotes PDRS.

Browse the [figure gallery](figures/README.md) or consult the [claim index](reproduction/claims.csv). Each [experiment](experiments/README.md) links to a ZIP of historical tables. To extract only one archive, use `unzip -n results/allocation/E20_final_evaluation/data.zip -d runs/extracted/E20`. Secondary diagnostics included for context are identified in the [protocols](reproduction/README.md). The full permutation data and standalone browser are distributed separately. The report and exhibits are in Chinese. Authorship and redistribution terms await confirmation.
