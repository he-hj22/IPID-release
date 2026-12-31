# 从发布数据到图表

运行 `make setup-presentation` 准备图形与排版依赖。已发布的 [22 张科研图](../figures/README.md)可直接打开，无需安装。

- `make figures` 使用 Matplotlib、DejaVu Sans 与 Noto Sans CJK SC 生成 PDF 和 300 dpi PNG。[脚本](render_figures.py)中的 style 统一配色与字体。五张配对图使用[保留字段](plots/inputs/sources.csv)，其余图从各实验 ZIP 流式读取。图号、数据包和章节见[图源索引](../reproduction/figure-index.csv)。
- `make tables` 在终端打印所选正式试次的统计量。它独立读取历史 ZIP，不调用分配器，也不改写发表值。若要汇总自己的复跑，请按[字段说明](../reproduction/output-format.md)选同批次路径。
- `make reports` 只排版现有文稿和插图。重绘和排版会替换同名成品。所有复现实验均可独立于以上三个操作执行。
- 下载后用浏览器打开 [interactive/index.html](interactive/index.html)。完整枚举交互页与 32 份重标矩阵位于独立补充包，以免将大型二进制文件提交到代码库。
