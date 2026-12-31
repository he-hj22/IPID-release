#let edition = sys.inputs.at("edition")
#let slides = edition == "presentation"
#let ink = rgb("#112f46")
#let blue = rgb("#0f4d92")
#let teal = rgb("#007465")
#let muted = rgb("#466378")
#let pale = rgb("#edf4fa")
#let paper = read("../docs/study.md").trim().split("\n## ")
#let title = paper.first().slice(2).trim()
#let chapters = paper.slice(1).map(x => {
  let lines = x.trim().split("\n\n")
  let parts = lines.first().split(" · ")
  let plot = lines.at(2).starts-with("![")
  (topic: parts.first(), title: parts.last(), lead: lines.at(1),
    chart: if plot { lines.at(2).split("](").last().trim(")", at: end) },
    caption: if plot { lines.at(2).split("](").first().slice(2) },
    body: lines.slice(if plot {3} else {2}))
})
#set document(title: title, author: ())
#set text(font: ("Noto Sans CJK SC", "DejaVu Sans"), lang: "zh", fill: ink, size: if slides {16pt} else {10.8pt})
#set par(leading: 0.64em, justify: false)
#let label(x) = text(size: if slides {11pt} else {9pt}, fill: teal, weight: "bold", x)
#set page(width: if slides {960pt} else {210mm}, height: if slides {540pt} else {297mm},
  margin: if slides {(x: 49pt, y: 44pt)} else {(x: 18mm, y: 18mm)},
  header: context {label("IPID    /    IPv4 IDENTIFIER ALLOCATION"); h(1fr); label(if slides {"研究汇报"} else {"研究报告    /    1.0"})},
  footer: context {text(size: 9pt, fill: muted)[离线仿真　/　潜在分片重组冲突率 #h(1fr) #counter(page).display("01")]})
#let big(x) = text(size: if slides {28pt} else {20pt}, weight: "bold", fill: ink, x)
#let metric(n, desc) = block[
  #text(size: if slides {37pt} else {23pt}, weight: "bold", fill: blue, n)\
  #label(desc)]
#let key = grid(columns: (1fr,1fr,1fr), gutter: 10pt,
  metric("14.97%", "分桶基线 B"), metric("12.70%", "按包序差选组 Jφ"), metric("15.14%", "相对降幅"))
#let summary = [在 32 条预留的偏斜长突发路径上，改变编号组的复用次序，使平均潜在冲突率下降 2.26628 个百分点。分配表同为 16 KiB，时钟格界相同。]
#let banner(x) = block(width: 100%, fill: pale, inset: 12pt, radius: 3pt, x)
#if slides {
  v(43pt)
  label("研究问题    /    流量条件　　预测指标　　复用调度")
  v(14pt)
  text(size: 35pt, weight: "bold", title)
  v(16pt)
  text(size: 19pt, summary)
  v(28pt)
  key
  v(28pt)
  text(fill: muted)[收益集中在两个热点。其余目的合计冲突增加，单线程仿真耗时也更高。]
} else {
  big(title)
  v(6pt)
  summary
  v(6pt)
  key
  v(4pt)
  image("../figures/allocation.png", width: 100%)
  label("最终批   /   32 条路径配对　·　每条 5,242,880 包　·　95% t 区间为 2.11239 至 2.42017 个百分点")
  v(8pt)
  for (a, b) in (
    ("流量", "每窗平均 65,536 包时，均匀长突发的分桶未观测到冲突。改为 Zipf 后，原批达到 14.97%。热点独享计数器仍会回绕。"),
    ("预测", "固定换号逐包保留冲突标记，却改变增量。重标后众数命中 27.17%，利用同键两步历史可达 88.98%。"),
    ("代价", "第二热目的贡献最大。前两名外的 1,022 个目的合计平均多约 7,500 个冲突包。仿真耗时由 6.35 增至 34.85 ns/包。")
  ) {
    grid(columns: (45pt,1fr), text(weight: "bold", fill: blue, a), b)
    v(5pt)
  }
  banner[每包只计一次，依据窗口内是否存在同键同号前驱。研究未测量实际重组失败率。粗时钟无法保证短间隔保护，现有证据不足以建议部署。]
}
#let notes = (
  "16 位　/　65,536 个编号", "三个同号前驱　→　一个冲突包、三个同号对",
  "5% 活跃时间　×　20 倍活跃期速率", "",
  "逐键独占顺序 14.97872%　　离线下界 9.97878%", "",
  "0, 1, 2, 3　→　0, 2, 1, 3", "",
  "增益 = 无条件模型损失 − 历史模型损失", "8 条路径出现反例　/　独立路径仍为 32 条",
  "上次使用 0 和 0.3　→　下一次选择在 0.7 和 1.1",
  "桶内包序差 p = 2,048 × 已完成组数 + 1",
  "基线 B　/　固定轮转 R　/　按包序差选组 Jφ", "", "",
  "每包时间　6.35 ns → 34.85 ns")
#if edition != "executive-summary" {
  for (i, c) in chapters.enumerate() {
    if slides or calc.even(i) {pagebreak()} else {v(12pt); line(length: 100%, stroke: 0.6pt + rgb("#cddde7")); v(10pt)}
    label(c.topic + "   /   " + str(i+1))
    v(if slides {6pt} else {3pt})
    text(size: if slides {26pt} else {15pt}, weight: "bold", c.title)
    v(4pt)
    text(size: if slides {17pt} else {11.6pt}, fill: blue, weight: "bold", c.lead)
    if c.chart != none {
      align(center, image(c.chart, width: if slides {573pt} else {347pt}))
      if not slides {align(center, text(size: 9pt, fill: muted, c.caption))}
    } else if slides {
      v(20pt)
      banner(text(size: 20pt, weight: "bold", notes.at(i)))
      v(16pt)
      text(size: 15pt, c.body.last())
    }
    if not slides {
      for p in c.body {par(p)}
    }
  }
  if not slides {
    pagebreak()
    big("读表、复算与参考资料")
    v(10pt)
    for (name, body) in (
      ("01   /   流量与容量", "results/traffic 中的 baseline 为独立快照，burst 和 skew 是连续流。capacity 给出独占顺序与离线下界。scores 与 common 分别报告每种时序下的合格对、交集位置。"),
      ("02   /   历史与表示", "results/predictability 的 synthetic 与 replay 用于比较模型。rules 与 fixed_orders 分开列出逐路径反例及固定重标后的均值排序。information 给出两步模型损失差。"),
      ("03   /   调度与代价", "results/allocation 的 differences 筛选 last。paired 的 saved 为冲突报文数之差，pairs_saved 为同号对数之差。按目的代价见 rates 和 ranks，计算成本见 timing。"),
      ("复算范围", "从仓库根目录运行 make summarize，可用逐次整数计数重算主要均值。make predictability 重建一条原批路径的预测，make allocation 重新生成最终批的 B 与 Jφ。数据来源见 reproduction/provenance.csv。"),
      ("数据来源", "MAWI Working Group Traffic Archive，Samplepoint F。三片从日本时间 14 时开始，取合格计数最高的四个源类别合并回放。匿名源不必对应同一物理发送端。"),
      ("参考文献", "Daymude et al. A Taxonomy and Comparative Analysis of IPv4 Identifier Selection Correctness, Security, and Performance. ACM Computing Surveys, 2025. arXiv:2406.06483. 对照实现 DaymudeLab/IPIDSurvey-Code，提交 421520b。"),
      ("协议背景", "J. Touch. Updated Specification of the IPv4 ID Field. RFC 6864, 2013. 研究中 T 是指定的统计回溯窗口，不能直接当作协议的最大报文生存期。")
    ) {label(name); par(body); v(8pt)}
  }
}
