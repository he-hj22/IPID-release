# 阅读与汇报

|成品|使用场合|来源|
|---|---|---|
|[一页摘要](summary/executive-summary.pdf)|快速阅读，用最终批把收益与代价放在同页|[摘要入口](summary/source/main.typ)|
|[研究报告](paper/research-report.pdf)|32 页，研究设计、21 项实验、讨论、限制与来源|[正文入口](paper/source/main.typ)|
|[演示稿](presentation/presentation.pdf)|19 页，16∶9，比对三项问题的关键图|[幻灯片入口](presentation/source/main.typ)|
|[补充材料](supplementary/supplementary-material.pdf)|6 页，深入阅读预测指标、反例、时钟与成本|[附录入口](supplementary/source/main.typ)|

文字与图从 [Markdown 章节](../docs/study.md) 和[图源清单](../reproduction/figure-index.csv)读取。四份入口引用[共享版式](source/layout.typ)，由[发布脚本](../scripts/reports.py)传入内容与版次。编辑后在项目根目录单独执行 `make reports`，不会调用实验或重绘插图。数学细节、协议和完整反例见[研究导航](../docs/README.md)。
