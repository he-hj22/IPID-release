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
#let summary = [在 32 条预留的偏斜长突发路径上，改变编号组的复用次序，使平均潜在冲突率下降 2.26628 个百分点。分配表同为 16 KiB，时钟格界相同。]
#let banner(x) = block(width: 100%, fill: pale, inset: 12pt, radius: 3pt, x)
#if edition == "supplementary-material" {
  label("技术附录   /   1.1")
  v(12pt)
  big("预测、调度与代价")
} else if slides {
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
  image("/figures/allocation/F20_final_evaluation.png", width: 100%)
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
  section("阅读路线")
  for (topic, desc) in (("研究设计　/　3–6","协议边界、研究问题、统计单位与样本冻结"),("流量与容量　/　7–14","E01–E08　泊松快照、连续回溯与链路时序"),("可预测性　/　15–19","E09–E13　双射、历史模型与穷举反例"),("复用调度　/　20–28","E14–E21　机制对照、最终检验与成本"),("证据边界　/　29–32","讨论、限制、结论和可复查来源")) {
    v(10pt)
    text(size:13pt,weight:"bold",fill:blue,topic)
    par(desc)
  }
  v(16pt)
  banner[图号 F 与实验号 E 按主题对齐，E21 另附 F22 计时。每页下方给出图源实验和原表。报告最后一批只指 last。每个实验目录附有原始数据压缩包和取数指引。]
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
