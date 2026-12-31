#let edition = sys.inputs.at("edition")
#let slides = edition == "presentation"
#let ink = rgb("#112f46")
#let blue = rgb("#0f4d92")
#let teal = rgb("#007465")
#let muted = rgb("#466378")
#let pale = rgb("#edf4fa")
#let title = "突发与偏斜流量下的 IPv4 ID 分配机制"
#let book = json(bytes(sys.inputs.at("content")))
#set document(title: title, author: ())
#set text(font: ("Noto Sans CJK SC", "DejaVu Sans"), lang: "zh", fill: ink, size: if slides {16pt} else {10.8pt})
#set par(leading: 0.64em, justify: false)
#let label(x) = text(size: if slides {11pt} else {9pt}, fill: teal, weight: "bold", x)
#set page(width: if slides {960pt} else {210mm}, height: if slides {540pt} else {297mm},
  margin: if slides {(x: 49pt, y: 44pt)} else {(x: 18mm, y: 18mm)},
  header: context {label("IPID    /    IPv4 IDENTIFIER ALLOCATION"); h(1fr); label(if slides {"研究汇报"} else {"研究报告    /    1.1"})},
  footer: context {text(size: 9pt, fill: muted)[离线仿真　/　潜在分片重组冲突率 #h(1fr) #counter(page).display("01")]})
#let big(x) = text(size: if slides {28pt} else {20pt}, weight: "bold", fill: ink, x)
#let metric(n, desc) = block[
  #text(size: if slides {37pt} else {23pt}, weight: "bold", fill: blue, n)\
  #label(desc)]
#let key = grid(columns: (1fr,1fr,1fr), gutter: 10pt,
  metric("14.97%", "分桶基线 B"), metric("12.70%", "PDRS（Jφ）"), metric("15.14%", "相对降幅"))
#let summary = [热点用完编号后，当前包的选择仍会影响下一包。包序差复用调度（PDRS）在 32 条预留的合成长突发路径上将平均潜在冲突率降低了 2.26628 个百分点。]
#let banner(x) = block(width: 100%, fill: pale, inset: 12pt, radius: 3pt, x)
#if edition == "supplementary-material" {
  label("技术附录   /   1.1")
  v(12pt)
  big("预测、调度与代价")
} else if slides {
  v(43pt)
  label("研究主线    /    编号耗尽　　指标选择　　复用次序")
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
  image("/figures/allocation/F20_final_evaluation.png", width: 100%)
  label("最终批   /   32 条路径配对　·　每条 5,242,880 包　·　95% t 区间为 2.11239 至 2.42017 个百分点")
  v(8pt)
  for (a, b) in (
    ("流量", "长突发下，流量均分给 1,024 个目的时没有观察到分桶冲突。流量集中后，即使热点独享计数器，仍有约 15% 的报文发生潜在冲突。"),
    ("预测", "固定换号使增量众数的预测命中率从 91.95% 降至 27.17%，但每一包的冲突标记都没变。因此直接用冲突包比例评价调度。"),
    ("代价", "第二热目的贡献最大。前两名外的 1,022 个目的合计平均多约 7,500 个冲突包。仿真耗时由 6.35 增至 34.85 ns/包。")
  ) {
    grid(columns: (45pt,1fr), text(weight: "bold", fill: blue, a), b)
    v(5pt)
  }
  banner[此前一个窗口内，若已有同源、同目的、同协议且同号的报文，当前包计一次冲突。研究未测量实际重组失败率。粗时钟无法保证短间隔保护，现有证据不足以建议部署。]
}
#let section(title) = {
  v(8pt)
  heading(level:1,outlined:true,text(size:19pt, weight:"bold", fill:ink, title))
  v(8pt)
}
#let essay(d) = {
  pagebreak()
  label("IPID   /   方法与讨论")
  section(d.title)
  banner(text(size:12pt, fill:blue, d.lead))
  for part in d.blocks {
    v(15pt)
    text(size:13pt, weight:"bold",fill:teal,part.at(0))
    par(text(size:11.8pt,part.at(1)))
  }
}
#let paper = edition == "research-report"
#if paper {
  pagebreak()
  section("从编号耗尽到改变复用次序")
  banner[先看第 3 页的两个编号。当前包无论选哪个都会冲突，下一包的结果却取决于这次选择。后面的实验逐步把这一观察放到有 65,536 个编号、多个目的和有限计时精度的环境中检验。]
  for (topic, desc) in (
    ("定义冲突　/　3–6","同一个编号可以服务不同的目的。先确定哪些报文需要放在一起比较，再区分受影响的报文数和同号报文对数。"),
    ("定位流量压力　/　7–14","固定平均速率，分别改变突发时长和目的分布。即使让热点独占计数器，旧编号也可能来不及离开观察窗口。"),
    ("选择评价指标　/　15–19","只改变编号的名字就能改变预测分数，却保留全部冲突。因此，用预测分数判断复用方案优劣可能得出错误结论。"),
    ("改变复用次序　/　20–28","隔离热点仍有冲突。我们转向分组选号，用发包数量估计闲置时间。第 26 页比较新路径上的结果，随后两页分解收益与成本。"),
    ("限定结论　/　29–32","总冲突包数下降时，一些目的可能承担更多冲突。结合反例、计算成本和样本来源，说明哪些结论仍需新证据。")
  ) {
    v(13pt)
    text(size:13pt,weight:"bold",fill:blue,topic)
    par(desc)
  }
  v(16pt)
  banner[实验编号以 E 开头，图号以 F 开头。最终检验为 E20，原表批次为 last。复现手册以该实验为例，从一条路径算到全部 32 条路径的平均差。]
  for d in book.start {essay(d)}
}
#if slides or paper {
  for c in book.chapters {
    if slides and not c.slide {continue}
    pagebreak()
    label(c.topic + "    /    " + c.id + "    /    " + c.caption)
    if slides {
      v(5pt)
      text(size:23pt, weight:"bold", c.question)
      v(3pt)
      align(center,image(c.image,width:554pt))
      text(size:15.2pt,fill:blue,weight:"bold",c.observation)
    } else {
      section(c.question)
      par(text(size:11.5pt,c.method))
      v(5pt)
      image(c.image,width:100%)
      label(c.caption)
      v(10pt)
      banner(text(size:11.6pt,weight:"bold",fill:blue,c.observation))
      v(8pt)
      par(text(size:11.5pt,c.limit))
      v(1fr)
      text(size:9pt,fill:muted,"原表    /    "+c.source+"      ·      "+c.claims)
    }
  }
}
#if paper {
  for d in book.end {essay(d)}
}
#if edition=="supplementary-material" {
  for (i,c) in book.notes.enumerate() {
    if i>0 {pagebreak()}
    section(c.title)
    par(text(size:12pt,c.lead))
    v(15pt)
    image(c.image,width:100%)
    v(10pt)
    banner(c.detail)
    v(12pt)
    label(c.source)
  }
}
