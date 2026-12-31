# 数据与文献

[试次清单](manifest.csv)指向开发基线的原始文件。burst 选单目的最高速格，skew 选多目的最高速长重突发。prediction 保留原顺序 S1 和 S2 的 U 与 Joint。allocation 只保留最后一批 S1 的 B、P、C、R、Jφ。每行是一次试验中的一个条件，跨算法配对，不能把多行当作独立路径。

[MAWI Samplepoint F](https://mawi.wide.ad.jp/mawi/samplepoint-F/) 提供 2007-01-01、2007-01-09 和 2008-04-09 三片时序。各片当地时间 14:00 开始，持续 15 分钟。按日期查找源档并遵守其使用条件。研究使用筛选后的 UDP、ICMP 通信类别和时点，取四个源类别，见[输入摘要](../results/traffic/profiles.csv)。仿真重新生成 ID。发布包只含聚合统计，不含流量、抓包或处理缓存。

基线采用 Daymude 等人的 [A Taxonomy and Comparative Analysis of IPv4 Identifier Selection Correctness, Security, and Performance](https://arxiv.org/abs/2406.06483) 及[对应实现](https://github.com/DaymudeLab/IPIDSurvey-Code/tree/421520b448e4772b69f880735ff8eac69e9541d8)。协议背景见 [RFC 6864](https://www.rfc-editor.org/rfc/rfc6864)。原子报文、最大报文生存期与仿真回溯窗口需分别理解。
